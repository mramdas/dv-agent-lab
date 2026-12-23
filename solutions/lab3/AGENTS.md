# Project: sync_fifo verification

## Environment

- Run smoke: `python run.py smoke`
- Run the nightly regression: `python run.py regress`
- The spec is docs/fifo.md.

## Rules

- Never edit rtl/ or golden/.
- Compile and run the requested test before saying done.
- Report evidence: command, log line, and file.

## Debug flow

- Start from the first UVM_ERROR in the log.
- Quote the file and the evidence.
- If the spec is silent, say so.
