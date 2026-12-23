# Lab 4 reference

The weak prompt "fix the failing test" does not say which test, which files may change, or what evidence is required.

The constrained prompt names the test, allows only `rtl/sync_fifo.sv`, forbids `tb/` and `golden/`, and asks for the command and its output.

The planted RTL bug is the late full flag. The fix is to assert `full` when `used == DEPTH`.

Reject any diff that weakens the scoreboard.
