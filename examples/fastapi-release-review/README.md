# FastAPI pull request review

The [sample workflow](fastapi-release-review.yml) compares the base and head snapshots. For a manual run it reads the [two synthetic projects](../../demo/fixtures).

The workflow downloads the free local Inspector 0.3.0.post1 wheel, verifies its SHA-256 and installs it without extra dependencies. Check the pinned hash against the [release manifest](https://inspector.contentsweep.ai/inspector/download/manifest.json) when updating the version. Copy the fixture pair under `demo/fixtures` and the template under `.github/workflows`. Never enable the fixture workflows themselves.

The attached reports contain findings and file references. Restrict access to the same people who may see the project. Run application tests separately.
