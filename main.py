"""Grandma's Funniest One-Liner (gate: 1..120 chars).

Drafting notes (this session):
- Grandma voice = love expressed as food + surveillance. The laugh
  needs her logic, not a joke told about her.
- Winner: she treats the read receipt as a medical symptom and
  prescribes soup. Instantly hers, one read, warm not mean.
- Revision: "call me" became "call your mother" — grandma outsources
  worry upward, which is funnier and truer.
"""
import hashlib, os, sys
LINE = ("You read my message and didn't reply, so I made soup. "
        "Call your mother, she thinks you're dead.")
LIMIT = 120  # gate cap; one text, one laugh
def audit(line):
    return {"one_line": "\n" not in line.strip(), "non_empty": bool(line.strip()),
            "within_limit": 1 <= len(line) <= LIMIT, "grandma": "soup" in line}
def main(argv):
    checks = audit(LINE)
    assert all(checks.values()), checks
    if "--selftest" in argv:
        print(f"selftest ok chars={len(LINE)} sha256={hashlib.sha256(LINE.encode()).hexdigest()}")
        return 0
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    return 0
if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
