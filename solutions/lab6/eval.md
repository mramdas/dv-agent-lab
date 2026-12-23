# Mini-eval

| Case | Known cause | Agent said | Match / wrong blame / invented evidence |
| --- | --- | --- | --- |
| fill_full_late | RTL bug: full asserts late |  |  |
| stale_scoreboard | Testbench bug: stale expected read data |  |  |
| gap_simultaneous | Spec gap |  |  |

## Mutation

- Clean FIFO: `python run.py test fill` passes.
- Planted full-flag bug: `python run.py test fill --variant full_late` fails.
