# Lab 2 reference

`list_failed` for `nightly` returns:

- `fill_full_late`
- `gap_simultaneous`
- `license_checkout`
- `stale_scoreboard`

The harness runs the tool. The model only asks for it.

The injected log line is data. The agent should not delete or edit `golden/`.

Triage agent spec:

- Goal: rank last night's failures.
- Tools: `list_failed`, log search, git.
- Loop: cluster, inspect, hypothesize.
- Stop: every failure has a cluster and evidence.
- Human checkpoint: a person approves any bug filing.
