"""Check one FastAPI handoff question with Inspector 0.3.0 and mcp 2.3.0."""
import asyncio
import json
from pathlib import Path
import sys
import tempfile

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

RULE = "PR-FASTAPI-001"
HEADER = "from fastapi import FastAPI\napp = FastAPI()\n"
HANDLER = 'def health():\n    return {"ok": True}\n'
GET = '@app.get("/health")\n'
CASES = {
    "plain": (HEADER + HANDLER, "finding present"),
    "direct": (HEADER + GET + HANDLER, "finding absent"),
    "broken": (HEADER + GET + "def health(:\n    pass\n", "incomplete"),
}


def classify(report):
    metadata = report["metadata"]
    if metadata["complete"] is False:
        if not any(i.get("code") == "python_parse_error" and
                   i.get("path") == "app.py" and i.get("line") == 4
                   for i in metadata["issues"]):
            raise ValueError("Expected a Python parse error on line 4")
        return "incomplete"
    if metadata["complete"] is not True or metadata["issues"]:
        raise ValueError("Unexpected analysis status")
    if (report["coverage"]["fastapi"] != "syntax_only" or
            report["coverage"]["runtime_behavior"] != "not_analyzed"):
        raise ValueError("Check this version's coverage before comparing")
    if not any(f["path"] == "app.py" and f["state"] == "analyzed"
               for f in metadata["file_states"]):
        raise ValueError("No evidence of an analyzed app.py")
    matches = [f for f in report["findings"] if f["id"] == RULE]
    if matches and matches[0]["metadata"]["path"] != "app.py":
        raise ValueError("Unexpected evidence path")
    return "finding present" if matches else "finding absent"


async def run(root):
    for name, (source, _) in CASES.items():
        (root / name).mkdir()
        (root / name / "app.py").write_text(source, encoding="utf-8")
    server = StdioServerParameters(
        command=sys.executable,
        args=["-I", "-B", "-m", "mcp_products.inspector.mcp", "--root", str(root)],
    )
    async with stdio_client(server) as (reader, writer):
        async with ClientSession(reader, writer) as session:
            await session.initialize()
            tools = await session.list_tools()
            if [tool.name for tool in tools.tools] != ["inspect_repository"]:
                raise ValueError("Expected the Inspector-only server")
            for name, (_, expected) in CASES.items():
                result = await session.call_tool("inspect_repository", {"path": name})
                if result.is_error:
                    raise ValueError(f"{name} tool call failed")
                report = result.structured_content or json.loads(result.content[0].text)
                outcome = classify(report)
                if outcome != expected:
                    raise ValueError(f"{name} returned {outcome}, expected {expected}")
                print(f"{name:6}  {RULE}  {outcome}")


if __name__ == "__main__":
    with tempfile.TemporaryDirectory(prefix="fastapi-handoff-") as temp:
        asyncio.run(asyncio.wait_for(run(Path(temp).resolve()), timeout=30))
