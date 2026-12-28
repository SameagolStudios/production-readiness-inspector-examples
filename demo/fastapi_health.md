# Can I check a FastAPI health route without starting the app?

You can check whether the source declares a route directly. A Python function called `health` alone gives FastAPI no URL to serve. In this example, one decorator connects the function to `GET /health`.

```diff
 from fastapi import FastAPI
 app = FastAPI()
+@app.get("/health")
 def health():
     return {"ok": True}
```

The [FastAPI guide to path operations](https://fastapi.tiangolo.com/tutorial/first-steps/) explains how the decorator links a method and path to a function. During handoff, ask two questions. What did the reviewer actually check? What still needs a running app?

## Try the three cases locally

Start with the [public examples and local installation steps](../README.md#run-the-example-locally). Install the verified free 0.3.0.post1 wheel and `mcp==2.3.0` in a Python 3.12 environment. From the examples repository root, run the [example client](fastapi_health.py).

```bash
.venv/bin/python demo/fastapi_health.py
```

The client creates three temporary folders, starts the local MCP server with just that temporary root and calls `inspect_repository` once per folder. It does not import the example apps or use a hosted account. The folders are removed when the client finishes.

```text
plain   PR-FASTAPI-001  finding present
direct  PR-FASTAPI-001  finding absent
broken  PR-FASTAPI-001  incomplete
```

- **Plain function.** The file parsed. Inspector found no direct conventional GET health route for this app in the module. Check included routers and custom paths before opening a bug.
- **One decorator added.** The file parsed and the finding cleared. A constant response can still say “OK” while a required database is down.
- **Broken function signature.** The decorator is still visible in the file, but line 4 has a syntax error. Check `metadata.complete` and `metadata.issues` before reading the findings. Fix the parse error and rerun the check.

## What to put in the handoff

For the second case, a reviewer could write the following.

> I found a direct GET /health declaration in app.py. The static check covered syntax only. I haven’t started the app or checked its dependencies. Before release, test the deployed path and check readiness with a required dependency unavailable.

If your app mounts a router or uses a custom path, follow that route in the actual app configuration. Avoid adding a second endpoint just to clear a finding.
