"""Check the files behind two clean Inspector reports on the supplied example."""
import asyncio
import json
from pathlib import Path
import shutil
import tempfile

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

FILES = ("app.py", "Dockerfile", ".github/workflows/ci.yml")


def missing_inputs(report):
    meta = report["metadata"]
    if meta["complete"] is not True or meta["issues"]:
        raise ValueError("Inspection incomplete. Read the report before comparing.")
    seen = {row["path"] for row in meta["file_states"] if row["state"] == "analyzed"}
    return sorted(set(FILES) - seen)


async def inspect(session, name, baseline=None):
    args = {"path": name}
    if baseline is not None:
        args["baseline"] = baseline
    reply = await session.call_tool("inspect_repository", args)
    if reply.is_error:
        raise ValueError(f"Inspection failed for {name}")
    return reply.structured_content or json.loads(reply.content[0].text)


async def run(root):
    fixtures = Path(__file__).resolve().parent / "fixtures"
    for case, source in (("before", "defective"), ("after", "corrected"),
                         ("partial", "corrected")):
        for path in FILES:
            if case == "partial" and path == "Dockerfile":
                continue
            dest = root / case / path
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_bytes((fixtures / source / path).read_bytes())
    command = shutil.which("prodcheck-mcp")
    if not command:
        raise SystemExit("Activate the Inspector environment first.")
    params = StdioServerParameters(command=command, args=["--root", str(root)])
    async with stdio_client(params) as (reader, writer):
        async with ClientSession(reader, writer) as session:
            await session.initialize()
            tools = await session.list_tools()
            if [tool.name for tool in tools.tools] != ["inspect_repository"]:
                raise ValueError("Expected only the local Inspector tool.")
            before = await inspect(session, "before")
            if missing_inputs(before) or len(before["findings"]) != 10:
                raise ValueError("Check the baseline files and Inspector version.")
            print("before   10 findings   all three files checked")
            for case in ("after", "partial"):
                report = await inspect(session, case, before)
                missing = missing_inputs(report)
                n = len(report["findings"])
                resolved = len(report["metadata"]["baseline"]["resolved_instances"])
                coverage = report["coverage"]
                if (report["verdict"] != "ready" or n != 0 or resolved != 10
                        or coverage["runtime_behavior"] != "not_analyzed"
                        or coverage["github_actions"] != "analyzed_subset"
                        or coverage["fastapi"] != "syntax_only"):
                    raise ValueError("Sample output changed. Review the raw reports.")
                expected = ["Dockerfile"] if case == "partial" else []
                if missing != expected:
                    raise ValueError(f"Unexpected file coverage for {case}")
                if missing:
                    decision = f"hold for missing {missing[0]}"
                else:
                    decision = "check runtime separately"
                print(f"{case:7}  {n} findings    {resolved} resolved    {decision}")


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as directory:
        asyncio.run(asyncio.wait_for(run(Path(directory).resolve()), timeout=45))
