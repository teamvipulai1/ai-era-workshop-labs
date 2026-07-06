# Lab 12 - Build a Tiny Eval Harness (Verify at Scale)
**Difficulty:** 4/5 | **Module 3** (slides 11 & 21: verification designed in)

You can't eyeball every AI output in production. An eval harness is how you
verify at scale - run many cases, score automatically, track a pass rate over
time. This is Tier-3 platform thinking (slide 9).

## Task
1. `classifier.py` sorts support tickets into a category. It's naive on purpose.
2. `evals.py` runs 12 labelled cases and prints a scorecard.
3. Run it: `python3 evals.py` -> see the baseline pass rate.
4. Improve `classify()` (rules, or wire in a real LLM call) and re-run. Watch
   the number move. THAT number is what you report, not vibes.

## The lesson
A pass-rate you can regress against beats "it felt better this time".
