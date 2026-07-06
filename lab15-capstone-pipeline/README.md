# Lab 15 - Capstone: an AI-Assisted Pipeline Step, End to End
**Difficulty:** 5/5 | **Capstone** (slides 37-39)

Bring the whole day together. Build one real pipeline improvement with all the
guardrails: a changelog generator that (a) reads real commit data, (b) uses a
verifiable prompt contract, (c) ships behind tests, (d) passes the red-line
scanner from Lab 13, (e) has a metric you could baseline.

## Task
1. `python3 changelog.py commits.json` -> generates a release-notes draft using
   a deterministic, rule-based summariser (swap in an LLM call where marked).
2. `python3 -m unittest test_changelog.py` -> the verification contract.
3. Run Lab 13's scanner over your output before "publishing".
4. Fill in `ROADMAP.md` - your 30/60/90 to put this in your real pipeline.

## Why this is the capstone
It's small, but it has every layer the deck argued for: context, verification,
gates, governance, and a metric. That's the difference between a demo and a
practice.
