#!/usr/bin/env python3
"""make.fun entry: The 3-Ingredient Home Recipe That Tastes Expensive.

Writes one line (1-160 characters) to /output/entry.txt: a cookable
3-ingredient recipe naming the three ingredients (sourdough, butter, egg)
and the trick that elevates it (browned butter, finished with flaky salt).
Pure Python 3.13 standard library only.
"""

import os
import sys

ENTRY = (
    "Sear thick sourdough in nutty browned butter, crown with a jammy "
    "6-minute egg and flaky salt \u2014 tastes like a \u00a314 bistro brunch."
)

MIN_CHARS = 1
MAX_CHARS = 160


def main() -> int:
    # Gate: one line, 1-160 characters, not only whitespace.
    text = ENTRY.strip()
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        print(f"entry length {len(text)} outside gate "
              f"[{MIN_CHARS}, {MAX_CHARS}]", file=sys.stderr)
        return 1
    if not text.strip():
        print("entry is only whitespace", file=sys.stderr)
        return 1
    if "\n" in text:
        print("entry must be a single line", file=sys.stderr)
        return 1

    # The grader provides /output; fall back to a local output/ dir so the
    # program can still be run and tested on a developer machine.
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        probe = os.path.join(out_dir, ".write-test")
        with open(probe, "w", encoding="utf-8") as fh:
            fh.write("")
        os.remove(probe)
    except OSError:
        out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                               "output")
        os.makedirs(out_dir, exist_ok=True)

    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)

    print(text)

    # Re-read the file and verify it is byte-identical to the entry and
    # within the competition gate (not only whitespace).
    with open(out_path, "rb") as fh:
        raw = fh.read()
    if raw != text.encode("utf-8"):
        print("verification failed: file bytes differ from entry",
              file=sys.stderr)
        return 1
    decoded = raw.decode("utf-8")
    if not (MIN_CHARS <= len(decoded) <= MAX_CHARS) or not decoded.strip():
        print("verification failed: file outside gate", file=sys.stderr)
        return 1
    if "\n" in decoded:
        print("verification failed: file is not a single line",
              file=sys.stderr)
        return 1
    # The brief requires exactly three ingredients and one elevating trick:
    # sourdough, butter, egg; the trick is the browned butter finished
    # with flaky salt. Confirm all of them are named in the entry.
    lowered = decoded.lower()
    for word in ("sourdough", "butter", "egg", "flaky salt"):
        if word not in lowered:
            print(f"verification failed: entry does not name {word!r}",
                  file=sys.stderr)
            return 1
    print(f"verified: {len(decoded)} characters, "
          f"{len(raw)} bytes, single line, within gate")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
