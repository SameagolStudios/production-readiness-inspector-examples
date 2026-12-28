# Inspector client setup

Inspect an authorized Python repository for static release issues and compare the results with a baseline. Use Python 3.12 on Apple Silicon macOS or x86_64 Linux for the packaged downloads. Choose the physical (non-symlink) path of a directory you are authorized to inspect. Run `pwd -P` there to see its path. Inspector checks static evidence only.

## Optional Studio prerelease

[Version 1.0.2](https://github.com/SameagolStudios/production-readiness-inspector-examples/releases/tag/v1.0.2) includes the local MCP bundle and Gemini CLI archives for Apple Silicon macOS and x86-64 Linux. Verify the downloaded file before opening it. Test in a separate client profile and keep your stable configuration until the new setup works.

~~~text
d65c08363cc7a6c1a0433a9787f9cccc80e6dbb614dcd899b6143785b6acf14a  production-readiness-inspector-1.0.2.mcpb
~~~

## Stable 1.0.1 MCP bundle

Download the [v1.0.1 MCP bundle](https://github.com/SameagolStudios/production-readiness-inspector-examples/releases/download/v1.0.1/contentsweep-production-readiness-inspector-1.0.1.mcpb) and check its SHA-256 before opening it in a compatible client.

~~~text
ce8eb5f0d69b02e294ed935f431f99b5541d40193595a9f24e491b8e7862f3d6  contentsweep-production-readiness-inspector-1.0.1.mcpb
~~~

## Gemini CLI

Review the [release files, checksums and permissions](https://github.com/SameagolStudios/production-readiness-inspector-examples/releases/tag/v1.0.1). In a trusted project, run the following commands.

~~~sh
gemini extensions install https://github.com/SameagolStudios/production-readiness-inspector-examples --ref=v1.0.1
gemini mcp list
~~~

## Claude Code and Codex

The skill contains instructions. Configure the local server separately using the [setup guide](skills/inspect-release/AGENT_SETUP.md). Review the command, paths and permissions before enabling it. Keep unrelated settings intact.

For Claude Code, add the shared marketplace once, then install this plugin.

~~~sh
claude plugin marketplace add SameagolStudios/supplier-feed-examples
claude plugin install contentsweep-inspector@contentsweep
~~~

For a manual install, copy [the entire skill directory](skills/inspect-release) into the intended project's `.agents/skills/inspect-release/` for Codex or `.claude/skills/inspect-release/` for Claude Code.

## First check

Use [the synthetic example](README.md#run-the-example-locally) before working with your own files. Installing the skill gives no permission to upload data, approve business decisions, spend credits or write to another system. Your client may send tool results to its model provider.
