# Lab 10 - Context Quality Decides Output Quality
**Difficulty:** 3/5 | **Module 1** (slide 11, principle 1)

Same feature, three context levels. Measure how output quality tracks input
quality - the workshop's central claim, made empirical.

## Task
Implement `validate_gstin` (Indian GST number check) three ways:
- **A - No context:** "write a function to validate a GST number"
- **B - Spec context:** paste SPEC.md
- **C - Spec + tests:** paste SPEC.md AND test_gstin.py, "make these pass"

Run `python3 -m unittest test_gstin.py` against each. Record pass counts in
RESULTS.md. The curve is the lesson.
