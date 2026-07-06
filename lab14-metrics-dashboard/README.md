# Lab 14 - DORA vs Vanity Metrics
**Difficulty:** 3/5 | **Module 3** (slides 21-22)

Two CSVs of the same pilot. `metrics.py` computes the numbers that survive a
CFO conversation (DORA + review depth) and flags the vanity metrics that don't.

## Task
1. `python3 metrics.py` -> baseline vs pilot comparison.
2. Notice: 'lines generated' and 'suggestions accepted' went UP while defect
   escape rate ALSO went up - the vanity metrics hid a quality regression.
3. Discuss: which numbers would you show your CFO? Which get an engineer a raise
   for the wrong reason? (slide 22)
