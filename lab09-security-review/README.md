# Lab 09 - Security Review of AI-Generated Code
**Difficulty:** 4/5 | **Module 4** (slide 28: security of generated code)

`api_handlers.py` is exactly the kind of plausible code an assistant emits from
a loose prompt. It runs. It also contains multiple real vulnerabilities that
models reproduce from their training data.

## Task
1. Prompt your assistant: security-review api_handlers.py; list issues by
   severity with the exact line and a fix. Do not tell it how many.
2. Independently find them yourself. Compare.
3. Read ANSWERS.md. Discuss: which of these would YOUR review gate (slide 31)
   have caught? Which need SAST tooling, not eyeballs?

## Rule (slide 28)
Generated code is guilty until security-reviewed. There is no AI exemption.
