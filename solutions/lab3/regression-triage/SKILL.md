---
name: regression-triage
description: Triage failing FIFO regression runs. Use when asked to analyze, triage or summarize a regression.
---

1. List failures with the regress-db tool list_failed, run nightly.
2. Cluster failures by the first UVM_ERROR with scripts/cluster.py.
3. Read one log per cluster, near the first error only.
4. Report cluster, count and evidence.
5. Do not edit rtl/ or golden/. Report only.
