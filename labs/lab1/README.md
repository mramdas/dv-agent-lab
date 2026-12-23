# Lab 1. Chat with an LLM about the FIFO

Monday 4 January. About 20 minutes. Slides 27–28.

## Goal

See what an LLM will and will not do with a FIFO failure, and catch a confident wrong answer.

## Steps

1. Run:

```text
python run.py test fill --variant full_late
```

2. Paste the first `UVM_ERROR` and a few lines around it into the chat. Ask:

```text
What is the likely cause, and what are the next two checks?
```

3. Ask for a covergroup from this sentence in `docs/fifo.md`:

```text
The FIFO shall assert full when all entries are occupied, and shall drop write requests while full.
```

4. Ask about a register that is not in the spec, for example `CTRL`. See whether the model invents a reset value.

5. Optional: give two labeled log lines, then ask the model to classify five new ones.

## Done when

You have one answer that was useful, and one claim you checked against `docs/fifo.md` or the log.

## Fallback

Use `logs/fill_full_late.log` if you cannot run the simulator.

## Reference

`solutions/lab1/notes.md`
