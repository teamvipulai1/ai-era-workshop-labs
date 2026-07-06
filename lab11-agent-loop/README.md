# Lab 11 - Watch an Agent Loop (Goal -> Plan -> Act -> Observe)
**Difficulty:** 4/5 | **Module 1** (slide 10: an agent is a loop, not magic)

A tiny, fully local "agent" with three safe tools (list_files, read_file,
word_count). No LLM needed - a scripted planner shows the LOOP so managers see
there's no magic, just iteration with tools + a stop condition.

## Task
1. Run `python3 agent.py "how many words in report.txt"`.
2. Read the printed trace: each Plan/Act/Observe step.
3. Open agent.py: find the loop, the tool allowlist, and the stop condition.
   These three are exactly what you govern in real agents (slides 10, 31).
4. Stretch: add a `line_count` tool. Notice you extended CAPABILITY by adding a
   TOOL, not by changing the model.
