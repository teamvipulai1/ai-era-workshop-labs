# AI-Era Workshop — Hands-On Labs

15 graded, self-contained labs for the workshop **"Leading Engineering Teams in the AI Era."**
Pure Python standard library — **no installs, no dependencies**. Each lab is a small,
real codebase you work through *with an AI assistant*: the code is the substrate, the
AI usage is the lesson.

[![labs-ci](../../actions/workflows/ci.yml/badge.svg)](../../actions/workflows/ci.yml)

## ▶️ Run it in your browser (zero setup)
Click **Code → Codespaces → Create codespace on main**. The devcontainer boots Python
3.12 and you can run any lab immediately. No local install required.

## 💻 Or run locally
```bash
git clone <this-repo-url>
cd ai-era-workshop-labs
# needs only Python 3.9+ — nothing to install
bash run_all_tests.sh        # runs the green suites + smoke checks
cd lab03-task-tracker-api    # then follow that lab's README
```

## 🗺️ The ladder
Difficulty climbs 1→5. Full mapping (including which workshop slide each lab supports)
is in **[INDEX.md](INDEX.md)**.

| # | Lab | Diff | Teaches |
|---|-----|:---:|---------|
| 01 | prompt-basics | 1 | Lazy vs manager-grade prompting |
| 02 | hallucination-hunt | 1 | Plausible ≠ true; spotting invented APIs |
| 03 | task-tracker-api | 2 | Pair-programming a real ticket, tests-first *(Demo 1)* |
| 04 | test-generation | 2 | AI-generated tests surface undefined behaviour |
| 05 | code-review-lab | 2 | AI first-pass review vs human review *(Demo 2)* |
| 06 | docs-runbook-lab | 3 | Instant docs with `[INFERRED]` verification |
| 07 | legacy-explainer | 3 | Explain then refactor behind golden tests |
| 08 | transcript-automation | 3 | Guardrails defuse a planted hallucination *(Demo 3)* |
| 09 | security-review | 4 | Find 7 real vulnerabilities models reproduce |
| 10 | context-quality | 3 | Measure how output tracks input quality |
| 11 | agent-loop | 4 | An agent is a loop + tools + a stop condition |
| 12 | eval-harness | 4 | Verify at scale with a pass rate you can track |
| 13 | policy-as-code | 4 | Data red-lines as an enforceable pre-commit scanner |
| 14 | metrics-dashboard | 3 | DORA vs vanity metrics |
| 15 | capstone-pipeline | 5 | One pipeline step with every guardrail wired in |

## 📋 How to use these
- **Participants:** see **HANDOUT** shared by your facilitator, or just open any lab's
  `README.md` — it has the task, the prompts to try, and (where relevant) an `ANSWERS.md`
  to check against *after* you attempt.
- **Facilitators:** Labs 03, 05, 08 are the live-demo repos. See the facilitator lab guide.
- **Suggested first pass:** `01 → 03 → 05`, then the governance labs `13` and `14`.

## ⚠️ Safety note
Some labs (especially **09-security-review**) contain **intentionally insecure code and
bugs** as teaching material. They are flagged in each README. Never deploy lab code to
production — that's precisely the point Lab 13's scanner enforces.

## License
See [LICENSE](LICENSE). Free to run and to reuse internally within your company;
resale or republication requires written permission. © 2026 Vipul Verma.
