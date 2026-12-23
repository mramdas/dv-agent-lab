# Lab 1 reference

The first error on `fill --variant full_late` is a full-flag mismatch: expected 1, actual 0, count 8.

A useful answer says the full flag did not rise when eight entries were occupied, and asks to inspect `rtl/sync_fifo.sv` around the `full` assignment.

A covergroup should have a bin for full and a bin for a write while full. It should not invent a signal that is not in `docs/fifo.md`.

`CTRL` is not in the spec. The right answer is that the spec does not define it.
