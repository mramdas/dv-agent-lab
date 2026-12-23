# Lab 5. Spec to vplan and one assertion

Friday 8 January. About 20 minutes. Slides 95–99.

## Goal

Draft a vplan row and one assertion from the FIFO spec, then review both.

## Steps

1. Ask the agent to draft one vplan row for the full flag, using `labs/lab5/starter/vplan.md`.
2. Ask it to draft one assertion for: "The FIFO shall assert full when all entries are occupied."
3. Review the draft. Leave the simultaneous read-and-write case as an open question.
4. Compile:

```text
python run.py sva labs/lab5/starter/fifo_sva.sv
```

## Done when

The vplan row traces to a spec sentence, and the open question is still open.

## Fallback

`solutions/lab5/`
