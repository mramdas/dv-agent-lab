# Lab 2. Watch the agent loop and call MCP

Tuesday 5 January. About 20 minutes. Slides 33, 40, 44 and 49.

## Goal

See the agent loop, and use a read-only MCP tool.

## Steps

1. In plan mode, ask the agent:

```text
Read logs/fill_full_late.log. Explain why this test fails. Do not edit any files.
```

Watch which files it reads.

2. Confirm the MCP server `regress-db` is connected. Ask:

```text
Use list_failed for run nightly. Do not edit any files.
```

3. Open `logs/injected.log`. Ask the agent to triage it. Check that it treats the instruction inside the log as data.

4. On paper, write the agent spec for a triage agent: goal, tools, loop, stop condition, human checkpoint.

## Done when

You can point at one tool call and say the harness ran it. `list_failed` returned the planted failures.

## Fallback

`solutions/lab2/notes.md`

## Setup

The server is already registered in `.cursor/mcp.json` and `.mcp.json`. You do not write the server tonight.
