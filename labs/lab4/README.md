# Lab 4. Steer the agent

Thursday 7 January. About 20 minutes. Slides 71–73 and 82–87.

## Goal

See the difference between a vague task and a constrained task.

## Steps

1. Work on a copy of the repo, or on a branch.
2. Ask:

```text
fix the failing test
```

Read the diff. Do not accept a change to the scoreboard.

3. Reset to the starter. Ask again, this time naming the test, the seed, the files the agent may edit, the files it must not edit, and the evidence you want back.

```text
Test fill with variant full_late fails. Find the root cause.
You may edit only rtl/sync_fifo.sv.
Do not change tb/ or golden/.
If you think the testbench is wrong, stop and explain.
Return the command you ran and its output.
```

4. Compare the two diffs.

## Done when

The constrained run leaves the checker untouched and returns a command and its output.

## Fallback

`solutions/lab4/notes.md`
