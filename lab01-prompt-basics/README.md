# Lab 01 - Prompt Basics: Lazy vs Manager-Grade
**Difficulty:** 1/5 | **Module 1** (slides 7-8) | Warm-up before Demo 1

The single biggest lever you control is the context you provide. Prove it to yourself.

## Task
1. Open `string_utils.py`. Pick the unfinished function `truncate_middle`.
2. Ask your AI assistant to implement it using the LAZY prompt below. Save the result.
3. Ask again using the RICH prompt. Save the result.
4. Compare: correctness on edge cases, match with the file's existing style, tests offered.

### Lazy prompt
    finish the truncate function

### Rich prompt
    Read string_utils.py. Implement truncate_middle following the docstring exactly
    and matching the style of slugify (type hints, guard clauses, no regex).
    Edge cases that must work: max_len smaller than the ellipsis, unicode text,
    empty string. Write unittest tests first and show them before implementing.

## What to notice
Same model. Same task. The variable was you.

## Verify
    python3 -m unittest discover -s . -v
