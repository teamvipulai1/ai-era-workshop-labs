# Demo Code Labs — Leading Engineering Teams in the AI Era

15 hands-on labs, graded 1→5 in difficulty, each mapped to a slide/module in
`workshop_deck.pptx`. All code is original, pure Python standard library (no
installs), and every runnable lab has been tested. Labs are designed so a
participant works *with an AI assistant* on them — the code is the substrate,
the AI usage is the lesson.

## How to use
- **Live in the room:** Labs 03, 05, 08 are the exact repos behind Demos 1, 2, 3.
- **Participant practice:** the rest are self-serve; each folder has a README
  with the task, the prompts to try, and (where relevant) an ANSWERS file to
  check against *after* attempting.
- **Run anything:** `cd <lab-folder>` then follow its README. Tests use
  `python3 -m unittest`.

## The ladder

| # | Lab | Diff | Maps to | What it teaches |
|---|-----|:---:|---------|-----------------|
| 01 | prompt-basics | 1 | M1 · slides 7–8 | Context quality changes output — lazy vs manager-grade prompt |
| 02 | hallucination-hunt | 1 | M1 · slide 7 | Plausible ≠ true; spotting invented APIs |
| 03 | task-tracker-api | 2 | **Demo 1** · 14–15 | Pair-programming a real ticket with tests-first |
| 04 | test-generation | 2 | M2 · slide 13 | AI-generated tests surface undefined behaviour |
| 05 | code-review-lab | 2 | **Demo 2** · 16 | AI catches mechanical issues, humans catch intent |
| 06 | docs-runbook-lab | 3 | Demo 2 · 16 | Instant docs with `[INFERRED]` verification tags |
| 07 | legacy-explainer | 3 | M2 · slide 13 | Explain then refactor legacy behind golden tests |
| 08 | transcript-automation | 3 | **Demo 3** · 24 | Guardrails + self-critique defuse a planted hallucination |
| 09 | security-review | 4 | M4 · slide 28 | 7 real vulns models reproduce; what needs SAST vs eyes |
| 10 | context-quality | 3 | M1 · slide 11 | Same feature, 3 context levels, measured pass rate |
| 11 | agent-loop | 4 | M1 · slide 10 | An agent is a loop + tools + a stop condition, not magic |
| 12 | eval-harness | 4 | M3 · slides 11,21 | Verify at scale: a pass rate you can regress against |
| 13 | policy-as-code | 4 | M4 · slides 29–30 | Data red-lines as an enforceable pre-commit scanner |
| 14 | metrics-dashboard | 3 | M3 · slides 21–22 | DORA vs vanity metrics; spotting a hidden regression |
| 15 | capstone-pipeline | 5 | Capstone · 37–39 | One pipeline step with every guardrail: context→gate→governance→metric |

## Suggested sequences
- **Half-day technical track:** 01 → 03 → 05 → 09 → 13.
- **Manager cohort (light coding):** 01 → 02 → 08 → 14 → 15 (read-and-run).
- **Full ladder:** in order, 01–15.

## Verified
Labs 03, 04, 07, 12, 15 ship with passing `unittest` suites. Labs 11, 13, 14
are runnable scripts with expected output described in their READMEs. Labs
carrying deliberate defects (02, 04, 09) document them in an ANSWERS file.

_All labs © Vipul Verma, created for this workshop. Reuse inside your own
delivery is encouraged; resale requires permission._
