# Synchronous FIFO

This is a synthetic lab design. It is not company IP.

## Interface

| Signal | Direction | Meaning |
| --- | --- | --- |
| `clk` | input | Clock |
| `rst_n` | input | Active-low reset, sampled on the rising edge of `clk` |
| `wr_en` | input | Write request |
| `wdata` | input | 8-bit write data |
| `rd_en` | input | Read request |
| `rdata` | output | 8-bit read data |
| `full` | output | High when all 8 entries are occupied |
| `empty` | output | High when no entries are occupied |
| `count` | output | Number of occupied entries, 0 to 8 |

## Rules

1. The FIFO has 8 entries and 8-bit data.
2. After reset, the FIFO is empty and `count` is 0.
3. A write is accepted when `wr_en` is high and the FIFO is not full.
4. A read is accepted when `rd_en` is high and the FIFO is not empty.
5. The FIFO shall assert `full` when all entries are occupied, and shall drop write requests while full.
6. The FIFO shall assert `empty` when no entries are occupied, and shall drop read requests while empty.
7. Data is read in the order it was written.

## Open question

The spec is silent on a simultaneous read and write while the FIFO is full. Do not invent a rule for that case. Record it as an open question.

## How to run

```text
python run.py smoke
python run.py test fill
python run.py regress
python run.py cover
```

## Lab cases

The nightly regression contains several failures. Classify each one from the evidence. The instructor notes say what was planted.
