# Lab 06 - Instant Documentation with [INFERRED] Verification
**Difficulty:** 3/5 | **Module 2, Demo 2 docs segment** (slide 16)

`billing/` is a working, undocumented module. Nobody who wrote it is still
on the team. Sound familiar?

## Task
1. Prompt: generate a README for billing/: purpose, key flows, how to test,
   failure modes an on-call engineer needs at 2am. Runbook format:
   Symptoms / Checks / Fixes / Escalation. Mark anything inferred rather than
   found in code with [INFERRED].
2. Verify every [INFERRED] tag against the code. Count: how many were right?
3. The number you get IS the lesson: drafts are cheap, verification is the job.

## Ground truth quirks to check the AI found
- GST is hardcoded 18% and applied AFTER discounts
- proration rounds half-up to whole rupees via ROUND_HALF_UP
- `charge` retries exactly twice, then writes a `failed_charges` row - it
  never raises to the caller
