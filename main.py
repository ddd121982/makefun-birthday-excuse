"""Funniest excuse for forgetting a birthday — make.fun entry (A tier).

Candidates: 1) calendar reminded me in a dream; 2) remembered at
11:58, drafted perfectly, then two days deciding if late was worse
(picked: precise time evidence + self-incriminating cost, ends on
the attached evidence); 3) burglar stole the reminder. Recent
titles avoided: silently-remembering, burglar, two-minutes-of-drafts.
"""
import os

# Revision: screenshot makes the evidence concrete and checkable.
ENTRY = ("I remembered at 11:58, wrote a perfect message, then spent "
         "two days deciding if sending it late made it worse — "
         "happy birthday, screenshot attached.")
MAX_CHARS = 200


def main():
    assert 1 <= len(ENTRY) <= MAX_CHARS and "\n" not in ENTRY
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out, exist_ok=True)
        path = os.path.join(out, "entry.txt")
        open(path, "w", encoding="utf-8").write(ENTRY)
    except OSError:
        os.makedirs("./output", exist_ok=True)
        path = "./output/entry.txt"
        open(path, "w", encoding="utf-8").write(ENTRY)
    print(ENTRY, f"({len(ENTRY)} chars, {path})")


if __name__ == "__main__":
    main()
