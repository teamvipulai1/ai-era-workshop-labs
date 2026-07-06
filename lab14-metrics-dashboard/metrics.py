"""Compare baseline vs pilot; separate signal metrics from vanity metrics."""
import csv

SIGNAL = {"lead_time_hours", "deploy_freq_per_week", "change_failure_rate_pct",
          "review_comments_per_pr", "defect_escape_per_100_prs"}
VANITY = {"lines_ai_generated", "suggestions_accepted_pct"}
# lower-is-better metrics
LOWER_BETTER = {"lead_time_hours", "change_failure_rate_pct",
                "defect_escape_per_100_prs"}


def load(path):
    with open(path) as f:
        return {r["metric"]: float(r["value"]) for r in csv.DictReader(f)}


def verdict(metric, base, pilot):
    if pilot == base:
        return "flat"
    better = (pilot < base) if metric in LOWER_BETTER else (pilot > base)
    return "improved" if better else "WORSE"


def main():
    base, pilot = load("baseline.csv"), load("pilot.csv")
    print("== SIGNAL METRICS (show the CFO) ==")
    for m in sorted(SIGNAL):
        print("  %-28s %8.1f -> %8.1f   %s"
              % (m, base[m], pilot[m], verdict(m, base[m], pilot[m])))
    print("\n== VANITY METRICS (ignore for decisions) ==")
    for m in sorted(VANITY):
        print("  %-28s %8.1f -> %8.1f" % (m, base[m], pilot[m]))
    print("\nREAD IT: review depth fell (6.2 -> 2.1) and defect escape rose")
    print("(4 -> 7) while 'lines generated' and 'accepted %' soared.")
    print("Vanity up, quality down. Decide on the signal metrics.")


if __name__ == "__main__":
    main()
