"""A minimal, LLM-free agent to make the loop concrete for non-engineers.

The 'planner' here is rule-based on purpose: the point is the CONTROL STRUCTURE
(loop, tool allowlist, stop condition), which is identical in a real LLM agent.
"""
import os
import sys

# --- TOOLS (the allowlist - real agents gate exactly this) ---
def list_files(_=""):
    return [f for f in os.listdir(".") if f.endswith(".txt")]

def read_file(name):
    if not name.endswith(".txt") or "/" in name or ".." in name:
        return "REFUSED: tool guardrail (only local .txt files)"
    if not os.path.exists(name):
        return "ERROR: no such file"
    with open(name, "r", encoding="utf-8") as f:
        return f.read()

def word_count(text):
    return str(len(text.split()))

TOOLS = {"list_files": list_files, "read_file": read_file, "word_count": word_count}


def plan(goal, memory):
    """Return the next (tool, arg) or None to stop. Rule-based stand-in for an LLM."""
    said = [m[0] for m in memory]
    target = None
    for tok in goal.split():
        if tok.endswith(".txt"):
            target = tok
    if "list_files" not in said and target is None:
        return ("list_files", "")
    if "read_file" not in said:
        return ("read_file", target or (memory[-1][1][0] if memory else "report.txt"))
    if "word_count" not in said and any(k in goal for k in ("count", "word", "how many")):
        return ("word_count", memory[-1][1])
    return None


def run(goal, max_steps=6):
    memory = []
    print("GOAL:", goal)
    for step in range(1, max_steps + 1):
        decision = plan(goal, memory)
        if decision is None:
            print("STOP: goal satisfied")
            break
        tool, arg = decision
        print("  step %d PLAN  -> call %s(%r)" % (step, tool, arg))
        result = TOOLS[tool](arg)
        preview = result if isinstance(result, str) else ", ".join(result)
        print("  step %d ACT   -> %s" % (step, preview[:70]))
        print("  step %d OBSERVE-> stored" % step)
        memory.append((tool, result))
    if memory and memory[-1][0] == "word_count":
        print("ANSWER:", memory[-1][1], "words")
    return memory


if __name__ == "__main__":
    goal = " ".join(sys.argv[1:]) or "how many words in report.txt"
    run(goal)
