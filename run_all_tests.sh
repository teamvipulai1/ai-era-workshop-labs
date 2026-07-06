#!/usr/bin/env bash
# Curated CI runner. Runs only the labs that are GREEN as shipped, and smoke-runs
# the runnable scripts. Labs 02/09 are inspection exercises (deliberate defects);
# lab10 is an unimplemented exercise (its test is meant to fail until you code it).
set -u
here="$(cd "$(dirname "$0")" && pwd)"
fail=0

run_suite() { # <dir> <discover-args...>
  echo "== unittest: $1 =="
  ( cd "$here/$1" && shift && python3 -m unittest "$@" ) || { echo "FAIL: $1"; fail=1; }
}
smoke() { # <dir> <cmd...>
  echo "== smoke: $1 =="
  ( cd "$here/$1" && shift && "$@" >/dev/null ) || { echo "FAIL smoke: $1"; fail=1; }
}

# Green unittest suites
run_suite lab01-prompt-basics    test_string_utils
run_suite lab03-task-tracker-api discover -s tests
run_suite lab04-test-generation  test_date_utils
run_suite lab07-legacy-explainer test_golden
run_suite lab15-capstone-pipeline test_changelog

# Scripts that should exit 0
smoke lab11-agent-loop      python3 agent.py "how many words in report.txt"
smoke lab12-eval-harness    python3 evals.py
smoke lab14-metrics-dashboard python3 metrics.py

# Governance scanner MUST flag the planted violations (exit non-zero = correct)
echo "== policy scanner (expect violations) =="
( cd "$here/lab13-policy-as-code" && python3 scan.py sample_commit/ >/dev/null ) \
  && { echo "FAIL: scanner did not flag violations"; fail=1; } \
  || echo "OK: scanner correctly blocked the sample commit"

# Every .py file must at least compile
echo "== compile all .py =="
find "$here" -name '*.py' -print0 | xargs -0 -n1 python3 -m py_compile || fail=1

if [ "$fail" -eq 0 ]; then echo ""; echo "ALL GREEN"; else echo ""; echo "SOME CHECKS FAILED"; fi
exit $fail
