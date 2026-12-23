# Nightly triage

| Cluster | Count | First error | Cause hypothesis | Confidence | Next action |
| --- | --- | --- | --- | --- | --- |
| A | 1 | scoreboard full mismatch exp=1 act=0 count=8 | RTL bug: full asserts late | high | Inspect the full assignment in rtl/sync_fifo.sv |
| B | 1 | scoreboard rdata mismatch exp=0x00 act=0x3f | Testbench bug: stale expected read data | medium | Inspect the scoreboard in tb/tb_fifo.sv |
| C | 1 | scoreboard count mismatch exp=8 act=7 | Spec gap: simultaneous read and write while full | medium | Ask the designer what that case should do |
| D | 1 | license checkout failed | Environment | high | Rerun after the license issue is cleared |

## Waiver draft

`full_and_empty` cannot be reached because full and empty are mutually exclusive. Draft only. A person approves any waiver.
