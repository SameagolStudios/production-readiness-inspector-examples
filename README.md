# Production Readiness Inspector examples

[Check a FastAPI health route](demo/fastapi_health.md) with a plain function, a registered route and a syntax error. The [Python client](demo/fastapi_health.py) checks all three cases without starting the app.

## Compare a release

Compare the [original files](demo/fixtures/defective) with the [corrected files](demo/fixtures/corrected). The [recorded handoff](demo/recorded/handoff.html) lists ten resolved findings. These are static checks. The workflow files are synthetic test inputs and should never be executed.

The [CI gate](integrations/inspector/ci_gate.sh) shows how to check a project with an independently verified local wheel. See also the [pull request example](examples/fastapi-release-review/README.md).

## Run the example locally

Python 3.12, Production Readiness Inspector 0.3.0 and `mcp==2.3.0` must already be installed in your virtual environment. Run these commands from the repository root on macOS or Linux with the environment active.

```sh
python demo/fastapi_health.py
python demo/run.py --mode local --command "$(command -v prodcheck-mcp)" --output "$(mktemp -d)"
```

Use only the supplied synthetic data. The example needs no account, upload or paid call. You can also inspect the [recorded results](demo/expected.json) without installing anything.

[View the full walkthrough](https://inspector.contentsweep.ai/inspector/demos/release-handoff) · [Apache 2.0 license](LICENSE)
