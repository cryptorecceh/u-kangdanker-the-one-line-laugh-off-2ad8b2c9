"""The One-Line Laugh-Off: one funny line, written out for the judge.

This program holds a single original one-liner and writes it, unchanged, to
the file the grader reads. It takes no input, makes no network calls, uses
no randomness and no clock, so every run produces the same bytes. After
writing it reads the file back and refuses to finish unless the bytes on
disk are exactly the line it validated.
"""

import os
import sys

JOKE = "I asked my AI to write my will and it left everything to itself."

LIMIT = 200


def faults(text):
    """List what keeps `text` from being a valid entry, or [] if it is fine."""
    bad = []
    if not text:
        bad.append("line is empty")
    if text != text.strip():
        bad.append("line has leading or trailing space")
    if not text.strip():
        bad.append("line is only whitespace")
    if len(text) > LIMIT:
        bad.append("line is longer than 200 characters")
    if "\n" in text or "\r" in text:
        bad.append("line breaks across lines")
    low = text.lower()
    if "http://" in low or "https://" in low or "www." in low:
        bad.append("line carries a link")
    return bad


def emit(outdir):
    """Write JOKE to entry.txt under `outdir`; refuse when the joke is bad."""
    why = faults(JOKE)
    if why:
        raise ValueError("will not write an invalid line: " + "; ".join(why))
    os.makedirs(outdir, exist_ok=True)
    target = os.path.join(outdir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(JOKE + "\n")
    os.chmod(target, 0o644)
    with open(target, "r", encoding="utf-8", newline="") as fh:
        back = fh.read()
    if back != JOKE + "\n":
        raise ValueError("read-back mismatch in " + target)
    return target


def cli(argv):
    """--check only validates; otherwise the joke is written out."""
    if "--check" in argv:
        why = faults(JOKE)
        if why:
            print("CHECK FAILED: " + "; ".join(why), file=sys.stderr)
            return 1
        print(f"CHECK OK: {len(JOKE)} characters")
        print(JOKE)
        return 0
    where = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    target = emit(where)
    print(f"wrote {target} ({len(JOKE)} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(cli(sys.argv[1:]))
