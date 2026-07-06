# Lab 13 - Governance as Code: a Pre-Commit Red-Line Scanner
**Difficulty:** 4/5 | **Module 4** (slides 29-30: data red-lines)

A policy nobody enforces is decoration. This scanner blocks the data red-lines
from slide 30 BEFORE they get committed - secrets, client identifiers, personal
data patterns. Wire it as a pre-commit hook.

## Task
1. `python3 scan.py sample_commit/` -> see it flag planted violations.
2. Read `policy.yaml` - the red-lines expressed as rules.
3. Extend: add a rule for your org (e.g., a client codename). Re-scan.
4. Discuss: this is the difference between a policy PDF and a policy that holds.

## Run
    python3 scan.py sample_commit/        # exits non-zero if violations found
