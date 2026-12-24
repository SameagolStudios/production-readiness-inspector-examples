# FastAPI pull request review

The [sample workflow](fastapi-release-review.yml) compares the base and head snapshots. For a manual run it reads the [two synthetic projects](../../demo/fixtures).

Use this template only in a private test repository with a trusted, separately supplied local Inspector 0.3.0 wheel in `vendor/`. Set `INSPECTOR_WHEEL_SHA256` in repository variables from the trusted distribution. Keep the filename used in the template. Copy the fixture pair under `demo/fixtures` and the template under `.github/workflows`. Never enable the fixture workflows themselves.

The attached reports contain findings and file references. Restrict access to the same people who may see the project. Run application tests separately.
