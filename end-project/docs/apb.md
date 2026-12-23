# APB slave

Synthetic end-project design.

## Rules

1. A transfer starts in SETUP with `PSEL` high and `PENABLE` low.
2. The next cycle is ACCESS, with `PSEL` and `PENABLE` high.
3. `PREADY` is always high.
4. Addresses `0x00`, `0x04`, `0x08` and `0x0C` are four 32-bit registers.
5. Any other address during ACCESS raises `PSLVERR`.
6. Reset clears the four registers.

## Open question

The spec does not say what happens if `PSEL` drops in the middle of ACCESS.
