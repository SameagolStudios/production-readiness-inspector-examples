# Production Readiness Inspector examples

[Sameagol Studios](https://sameagolstudios.com/inspector) · [Setup guide](https://sameagolstudios.com/inspector/docs) · [Sample run](https://sameagolstudios.com/inspector/demo) · [Synthetic sample ZIP](https://mcp.sameagolstudios.com/inspector/demo/demo.zip)

[Studio 1.0.2 prerelease](https://github.com/SameagolStudios/production-readiness-inspector-examples/releases/tag/v1.0.2) includes local MCP and Gemini CLI packages for Apple Silicon macOS and x86-64 Linux. Keep your existing setup until you verify the new one.

[Install for MCP or Gemini CLI](CLIENTS.md) · [Download v1.0.1](https://github.com/SameagolStudios/production-readiness-inspector-examples/releases/tag/v1.0.1) · [Agent skill](skills/inspect-release/SKILL.md)

[Check a FastAPI health route](demo/fastapi_health.md) with a plain function, a registered route and a syntax error. The [Python client](demo/fastapi_health.py) checks all three cases without starting the app.

## Compare a release

Compare the [original files](demo/fixtures/defective) with the [corrected files](demo/fixtures/corrected). The [recorded handoff](demo/recorded/handoff.html) lists ten resolved findings. These are static checks. The workflow files are synthetic test inputs and should never be executed.

The [CI gate](integrations/inspector/ci_gate.sh) shows how to check a project with an independently verified local wheel. See also the [pull request example](examples/fastapi-release-review/README.md).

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

[View the Studio sample](https://sameagolstudios.com/inspector/demo) · [Apache 2.0 license](LICENSE)
