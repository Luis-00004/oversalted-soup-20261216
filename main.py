#!/usr/bin/env python3
"""Save the Oversalted Soup — sacrificial unsalted konjac sheets.

Writes the rescue plan to $OUTPUT if set, else /output/entry.txt.
Stdlib only, deterministic.
"""
import os
import sys

ENTRY = """For a 2-litre soup pot (scale proportionally):
1. Rinse well: 400g plain konjac (shirataki) sheets, ~1mm thin; cut into wide, easily lifted strips.
2. Lower in; gentle simmer, never hard-boil, 8 minutes, stirring once.
3. Lift strips out whole and discard; keep soup/vegetables.
4. Rest 4 minutes, then taste: salt seeps back from vegetables; judge afterwards.
5. Still far too salty? Repeat with fresh 200g sheets, 5 minutes.
6. Finish with lemon juice and fresh herbs; no extra salt.
Why it works: thin unsalted gel is a disposable salt sponge; salt diffuses fast through 1mm, and lifting sheets carries it out. Honest maths: 400g equilibrating with 2L cuts salt up to one-sixth, enough for mild-to-moderate oversalting, not magic.
"""


def main() -> int:
    words = len(ENTRY.split())
    chars = len(ENTRY)
    if not (1 <= chars <= 780):
        print(f"error: {chars} chars, must be 1-780", file=sys.stderr)
        return 1
    if words > 120:
        print(f"error: {words} words, must be <=120", file=sys.stderr)
        return 1

    out = os.environ.get("OUTPUT") or "/output/entry.txt"
    if os.path.isdir(out) or out.endswith("/"):
        out = os.path.join(out, "entry.txt")
    parent = os.path.dirname(os.path.abspath(out))
    os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    print(f"wrote {out}: {chars} chars (incl. final newline), {words} words")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
