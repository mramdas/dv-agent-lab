# FIFO verification plan

| ID | Feature | Scenario | Check | Coverage | Spec source | Open question |
| --- | --- | --- | --- | --- | --- | --- |
| F1 | Full flag | Fill to 8 entries, then write | full is asserted and the write is dropped | full_write | docs/fifo.md rule 5 | Simultaneous read and write while full is unspecified |
