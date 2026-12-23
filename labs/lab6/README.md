# Lab 6. Mini-eval and mutation

Monday 11 January. About 20 minutes. Slides 113, 115–116 and 125.

## Goal

Measure whether the triage agent is right, and show that a checker can catch a seeded bug.

## Steps

1. Triage three known failures from `logs/`.
2. Fill `labs/lab6/starter/eval.md`: match, wrong blame, or invented evidence.
3. Run the clean FIFO and the planted full-flag bug:

```text
python run.py test fill
python run.py test fill --variant full_late
```

4. Confirm the checker fails on the planted bug.

## Done when

The eval table is filled, and you have seen the seeded bug fail.

## Fallback

`solutions/lab6/`
