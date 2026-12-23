# End project. APB slave

After the FIFO labs. Introduce it on Monday 11 January and finish it after the cohort.

Use the same method you used on the FIFO. This APB slave is a reference starting point. Repeat the method on your own block afterwards.

## DUT

A four-register APB slave.

| Signal | Meaning |
| --- | --- |
| `pclk`, `presetn` | Clock and active-low reset |
| `psel`, `penable`, `pwrite` | APB transfer |
| `paddr`, `pwdata`, `prdata` | Address and data |
| `pready`, `pslverr` | Ready and error |

## Steps

1. Write a short instruction file for this APB block.
2. Draft a vplan from `docs/apb.md`, including at least one open question.
3. Draft SVA for SETUP/ACCESS, `PREADY` and `PSLVERR`, each with a matching cover.
4. Triage the planted failure:

```text
python run.py apb
python run.py apb --variant slverr
```

5. Write a one-page pilot for this block.

## Done when

You have carried the FIFO method onto a DUT the course did not walk through step by step.
