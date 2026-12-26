# Task-to-tool reference

Parameter types and the source hash of the MCP declarations are in TOOLS.json.

## inspect_repository

Create a local Python/FastAPI release handoff with file-linked Python, Docker and Actions findings.

Use a prior result as baseline to distinguish current and resolved findings.
Paths are relative to the configured root. No target code runs; no network, uploads or remote
repositories. A ready result covers only shipped static rules. Check
complete, issues, coverage and findings before declaring a release ready.

- Task: Inspect local release evidence
- Prerequisites: Explicit configured root, relative contained path, compatible baseline if used
- Outputs: Bounded static findings, complete flag, issues and coverage
- Approval: Authorized read-only scan; no upload or target-code execution
- Credits: No credits consumed
- Retry: Safe unchanged read; timestamps can differ; ready is not runtime certification
