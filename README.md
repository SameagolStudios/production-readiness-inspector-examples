# Production Readiness Inspector examples

[Sameagol Studios](https://sameagolstudios.com/inspector) · [Setup guide](https://sameagolstudios.com/inspector/docs) · [Sample run](https://sameagolstudios.com/inspector/demo) · [Synthetic sample ZIP](https://mcp.sameagolstudios.com/inspector/demo/demo.zip)

[Studio 1.0.2 prerelease](https://github.com/SameagolStudios/production-readiness-inspector-examples/releases/tag/v1.0.2) includes local MCP and Gemini CLI packages for Apple Silicon macOS and x86-64 Linux. Keep your existing setup until you verify the new one.

[Install for MCP or Gemini CLI](CLIENTS.md) · [Download v1.0.1](https://github.com/SameagolStudios/production-readiness-inspector-examples/releases/tag/v1.0.1) · [Agent skill](skills/inspect-release/SKILL.md)

[Check a FastAPI health route](demo/fastapi_health.md) with a plain function, a registered route and a syntax error. The [Python client](demo/fastapi_health.py) checks all three cases without starting the app.

## Compare a release

Compare the [original files](demo/fixtures/defective) with the [corrected files](demo/fixtures/corrected). The [recorded handoff](demo/recorded/handoff.html) lists ten resolved findings. These are static checks. The workflow files are synthetic test inputs and should never be executed.

The [CI gate](integrations/inspector/ci_gate.sh) shows how to check a project with an independently verified local wheel. See also the [pull request example](examples/fastapi-release-review/README.md).

## How can CI catch a workflow permission regression?

Imagine a pull request changes a read-only workflow to `permissions: write-all`. Check the permission finding in the candidate and in its baseline. A text search alone also picks up commands that print those words.

Download [the Inspector sample ZIP](https://sameagolstudios.com/inspector/demo). From the extracted directory, run this Python 3 comparison of two recorded scans. Leave the synthetic workflows unexecuted.

```python
import json
from pathlib import Path
runs = json.loads(Path("expected.json").read_text())["result"]
for stage in ("before", "after"):
    report = runs[stage]
    hits = [f["evidence"][0]["locator"] for f in report["findings"]
            if f["id"] == "PR-CI-002"]
    print(stage, report["verdict"], hits)
```

The defective scan returns `needs_review` and points to `.github/workflows/ci.yml:3`. The corrected scan returns `ready` and an empty list. Compare the two files under `fixtures/defective` and `fixtures/corrected`. The corrected workflow grants `contents: read`, while a shell step still echoes the old permission text.

For a regression test, treat the corrected file as your baseline and the defective file as the candidate. Hold the candidate for review if the finding reappears. First confirm that both scans analyzed the workflow. This check covers a subset of workflow syntax and says nothing about whether a job ran successfully.

## Run the example locally

Use Python 3.12 in a new virtual environment. Download the [free local wheel](https://inspector.contentsweep.ai/inspector/download/contentsweep_prodcheck-0.3.0.post1-py3-none-any.whl) and verify its SHA-256 before installing. Run the following from the example repository root on macOS or Linux.

```sh
python3.12 -m venv .venv
. .venv/bin/activate
wheel="$(mktemp -d)/contentsweep_prodcheck-0.3.0.post1-py3-none-any.whl"
curl --fail --silent --show-error --location 'https://inspector.contentsweep.ai/inspector/download/contentsweep_prodcheck-0.3.0.post1-py3-none-any.whl' -o "$wheel" &&
  printf '%s  %s\n' 'cde0176ad237b2958b16ff9042abc50dbbb84f29b3b1f086ae93b3bdb4aaf2ad' "$wheel" | shasum -a 256 -c - &&
  python -m pip install "$wheel" 'mcp==2.3.0'
```

After the checksum and installation succeed, run the client.

```sh
python demo/fastapi_health.py
python demo/run.py --mode local --command "$(command -v prodcheck-mcp)" --output "$(mktemp -d)"
```

Use only the supplied synthetic data. The example needs no account, upload or paid call. You can also inspect the [recorded results](demo/expected.json) without installing anything.

## Can a clean FastAPI report miss a file?

Yes. Production Readiness Inspector from Sameagol Studios checks the files you give it. If the reviewer expects three files and receives two, the result can still say `ready`.

With the local wheel installed and the environment active, run [the coverage example](demo/inspect_scope.py) from this repository’s root.

```sh
python demo/inspect_scope.py
```

```text
before   10 findings   all three files checked
after    0 findings    10 resolved    check runtime separately
partial  0 findings    10 resolved    hold for missing Dockerfile
```

The client calls `inspect_repository` on three temporary folders. Both comparisons use the same original report. The second copy of the corrected release leaves out the Dockerfile. Both reports count ten resolved findings, but only one checked the revised container instructions.

Before you sign off, compare the files you expected with the analyzed paths in `metadata.file_states`. Here they are `app.py`, `Dockerfile` and `.github/workflows/ci.yml`. If a file was retired intentionally, confirm that with the release owner. If it was left out, get the missing file and repeat the check.

The example prints the hold. The tool reports file coverage. It checks FastAPI syntax and a subset of Docker and GitHub Actions instructions. Testing a running service is a separate step.

[View the Studio sample](https://sameagolstudios.com/inspector/demo) · [Apache 2.0 license](LICENSE)

## Does a root user in the builder stage reach the shipped container?

A multi-stage Dockerfile may use root during the build and then start a fresh runtime stage under a numeric user. A different final stage can inherit root through an earlier stage. Review the final stage and its lineage before changing the Dockerfile. In the [Inspector fixture](https://sameagolstudios.com/inspector/demo), the corrected example intentionally still contains `USER root` in the builder.

From the extracted demo, compare the saved scans with Python 3. This does not build images or run workflows.

```python
import json
from pathlib import Path

runs = json.loads(Path("expected.json").read_text())["result"]
for name in ("before", "after"):
    hits = [finding["id"] for finding in runs[name]["findings"]
            if finding["id"] == "PR-DOCKER-002"]
    print(name, hits)
```

The defective example contains the finding and the corrected example has none. Read the two Dockerfiles under `fixtures/defective` and `fixtures/corrected`: the defective runtime starts from the earlier `base` stage, while the corrected final stage sets `USER 10001`. The synthetic pinned digest is for parsing only. For a real release, verify the evaluated final-stage user in the image that will ship, including deployment overrides.

[Download the two static inspection fixtures](https://sameagolstudios.com/inspector/demo).

## Which Docker base images still need a fixed digest?

A tag can resolve to different image content over time. In the [Inspector example](https://sameagolstudios.com/inspector/demo), the final Docker stage in one fixture inherits from an earlier stage. Inspect the external base and the stage lineage before calling the release reproducible.

Run this with Python 3 next to the extracted sample. It reads two recorded static inspections.

```python
import json
from pathlib import Path

reports = json.loads(Path("expected.json").read_text())["result"]
for stage in ("before", "after"):
    ids = [item["id"] for item in reports[stage]["findings"]]
    print(stage, "mutable-base-finding", "PR-DOCKER-001" in ids)
```

Expect `before mutable-base-finding True` and `after mutable-base-finding False`. The second Dockerfile uses a synthetic digest to exercise parsing. For a real build, choose and record a verified digest for the intended platform, then review dependency locks and build inputs separately. A digest finding tells you about the Dockerfile and does not establish that a built image passed a startup or security check.

[Download the paired Dockerfiles and reports](https://sameagolstudios.com/inspector/demo).

## Where does Inspector report an unpinned GitHub Action?

A workflow can reference an external action by a moving tag. Inspector points to the `uses` declaration so a reviewer can decide which dependency to pin. The location helps distinguish two separate actions in the same file.

Use Python 3 from the extracted [Inspector sample](https://sameagolstudios.com/inspector/demo) to read the recorded before-and-after scans. Leave the example workflows disabled.

```python
import json
from pathlib import Path

runs = json.loads(Path("expected.json").read_text())["result"]
for name in ("before", "after"):
    findings = runs[name]["findings"]
    locations = [item["evidence"][0]["locator"] for item in findings
                 if item["id"] == "PR-CI-001"]
    print(name, locations)
```

The first report points to lines 8 and 11 of `.github/workflows/ci.yml`. The latter has no findings for that rule. The corrected fixture uses synthetic references for parsing. For a real workflow, confirm the full commit at the intended upstream release, pin it and retest the workflow in your normal review process.

[Download the two paired workflow fixtures](https://sameagolstudios.com/inspector/demo).
