# Lab 04 - AI Test Generation (and the bug it should find)
**Difficulty:** 2/5 | **Module 2** (slide 13: Test stage)

`date_utils.py` ships with exactly one happy-path test. One function contains
a real bug that the existing test does not catch.

## Task
1. Prompt your assistant: generate a thorough unittest suite for date_utils.py -
   edge cases, boundaries, invalid input. Do NOT tell it there's a bug.
2. Run the generated tests. At least one should fail if generation was good.
3. Diagnose: is the failing test wrong, or is the code wrong? (This judgment
   call is the actual skill.)
4. Fix the bug, keep the tests.

## Verify
    python3 -m unittest discover -s . -v

Spoiler in ANSWERS.md - only after you've tried.
