"""Red-line scanner. Pure stdlib so it runs anywhere as a pre-commit hook."""
import re
import sys
import os


def load_rules(path="policy.yaml"):
    """Minimal YAML reader for this flat schema (no PyYAML dependency)."""
    rules, cur = [], {}
    with open(path, encoding="utf-8") as f:
        for line in f:
            s = line.strip()
            if s.startswith("- id:"):
                if cur:
                    rules.append(cur)
                cur = {"id": s.split("id:", 1)[1].strip()}
            elif s.startswith("description:"):
                cur["description"] = s.split("description:", 1)[1].strip()
            elif s.startswith("pattern:"):
                pat = s.split("pattern:", 1)[1].strip().strip('"')
                cur["pattern"] = pat.replace('\\\\', '\\')
        if cur:
            rules.append(cur)
    return rules


def scan(target, rules):
    violations = []
    files = []
    if os.path.isdir(target):
        for root, _, names in os.walk(target):
            files += [os.path.join(root, n) for n in names]
    else:
        files = [target]
    for fp in files:
        try:
            with open(fp, encoding="utf-8", errors="ignore") as f:
                for lineno, line in enumerate(f, 1):
                    for r in rules:
                        if re.search(r["pattern"], line):
                            violations.append((fp, lineno, r["id"],
                                               r["description"]))
        except (IsADirectoryError, PermissionError):
            continue
    return violations


if __name__ == "__main__":
    target = sys.argv[1] if len(sys.argv) > 1 else "."
    here = os.path.dirname(os.path.abspath(__file__))
    rules = load_rules(os.path.join(here, "policy.yaml"))
    vs = scan(target, rules)
    if not vs:
        print("OK - no red-line violations")
        sys.exit(0)
    print("BLOCKED - %d red-line violation(s):" % len(vs))
    for fp, ln, rid, desc in vs:
        print("  %s:%d  [%s] %s" % (fp, ln, rid, desc))
    sys.exit(1)
