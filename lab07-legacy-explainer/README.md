# Lab 07 - Legacy Code: Explain, Then Refactor Behind Tests
**Difficulty:** 3/5 | **Module 2** (slide 13: explain legacy before touching it)

`legacy_report.py` is a 90-line function with cryptic names and magic numbers.
It works. The golden tests prove current behaviour.

## Task
1. Ask AI to EXPLAIN the function: inputs, outputs, business rules it encodes.
   Verify the explanation against the golden tests. Any rule it missed?
2. Ask for a refactor into named, testable functions - with the constraint:
   `python3 -m unittest test_golden.py` must still pass, unchanged.
3. Rerun the golden tests. Green = safe refactor. Red = the tests just saved you.

## The lesson
Tests-as-guardrails turn AI refactoring from gambling into engineering.
