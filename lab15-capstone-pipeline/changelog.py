"""Release-notes generator with a verifiable contract.

The summariser below is deterministic so tests can pin behaviour. Where marked,
swap in an LLM call - the CONTRACT (grouping, breaking-change flagging, no
invented entries) is what your tests enforce either way.
"""
import json
import sys

SECTIONS = [("feat", "Features"), ("fix", "Bug Fixes"), ("docs", "Documentation")]
# 'chore' intentionally excluded from user-facing notes


def generate(commits):
    lines = ["# Release Notes", ""]
    breaking = [c for c in commits if c.get("breaking")]
    if breaking:
        lines.append("## BREAKING CHANGES")
        for c in breaking:
            lines.append("- **%s:** %s (%s)" % (c["scope"], c["subject"], c["hash"][:7]))
        lines.append("")
    for typ, heading in SECTIONS:
        group = [c for c in commits if c["type"] == typ]
        if not group:
            continue
        lines.append("## " + heading)
        for c in group:
            # <-- swap this line for an LLM call to rewrite subject in prose;
            #     the tests below still enforce the contract.
            lines.append("- **%s:** %s (%s)" % (c["scope"], c["subject"], c["hash"][:7]))
        lines.append("")
    return "\n".join(lines).rstrip() + "\n"


if __name__ == "__main__":
    path = sys.argv[1] if len(sys.argv) > 1 else "commits.json"
    with open(path) as f:
        commits = json.load(f)
    print(generate(commits))
