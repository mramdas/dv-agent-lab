# Weekend lab. Triage and coverage

Saturday–Sunday 9–10 January. About 60–90 minutes.

## Goal

Triage the nightly regression, then close one coverage hole.

## Steps

1. Run `python run.py regress`.
2. Use the triage skill and `list_failed`.
3. Write `labs/weekend/report.md` with cluster, count, first error, suspect cause, confidence and next action.
4. Run `python run.py cover`.
5. Close one reachable coverage hole with a new test.
6. Draft a waiver for a bin that cannot be reached. Do not apply the waiver.

## Done when

The report separates the failures, and the waiver is still a draft.

## Fallback

`solutions/weekend/`
