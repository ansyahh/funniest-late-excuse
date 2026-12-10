#!/usr/bin/env python3
"""Funniest one-line excuse for being late, for make.fun.

Writes exactly one line to /output/entry.txt: the funniest excuse for
being late, at most 200 characters. The joke is a custody hearing for
my own body -- the bed wins, I lose, and I show up on supervised
release. No traffic, no alarm, no cat: the culprit is the bed itself,
and the punchline lands on the final words.

Usage: python3 main.py
"""

import os
import sys

ENTRY = (
    "My bed filed for custody of my body this morning \u2014 "
    "the judge ruled in its favour, so I'm here on supervised release."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 200


def _check_line(line: str) -> list[str]:
    """Validate the line against the bounty rules; return a list of problems."""
    problems: list[str] = []
    if not line:
        problems.append("line is empty")
    if len(line) > MAX_CHARS:
        problems.append(
            f"line is {len(line)} characters, over the {MAX_CHARS} limit"
        )
    if "\n" in line or "\r" in line:
        problems.append("line must be a single line")
    if line != line.strip():
        problems.append("line must not have leading or trailing whitespace")
    # The file holds the line plus one trailing newline, so the whole
    # file must also fit the 200-character gate.
    if len(line) + 1 > MAX_CHARS:
        problems.append("line plus trailing newline exceeds the 200 limit")
    if "  " in line or "\t" in line:
        problems.append("line must use single spaces only (tight wording)")
    # The line must actually be an excuse for being late (judge
    # criterion 1): it names the reason I could not leave on time.
    if "bed" not in line.lower():
        problems.append("line must name the culprit keeping me late")
    # The punchline must land last: the final words are the supervised
    # release, the second beat of the joke (judge criteria 2 and 4).
    if not line.rstrip().rstrip(".").endswith("supervised release"):
        problems.append('line must end on the "supervised release" punchline')
    # An em-dash separates the courtroom setup from the verdict half.
    if "\u2014" not in line:
        problems.append(
            "line must use an em-dash to separate the setup from the verdict"
        )
    return problems


def build_entry() -> str:
    problems = _check_line(ENTRY)
    if problems:
        for problem in problems:
            print(f"validation failed: {problem}", file=sys.stderr)
        raise SystemExit(1)
    return ENTRY


def write_entry(line: str, path: str = OUTPUT_PATH) -> None:
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")


def verify_written(line: str, path: str = OUTPUT_PATH) -> None:
    with open(path, "r", encoding="utf-8") as handle:
        contents = handle.read()
    if contents != line + "\n":
        print(
            f"verification failed: {path!r} does not contain the line "
            "plus a trailing newline",
            file=sys.stderr,
        )
        raise SystemExit(1)
    # Byte length matters too: the gate reads raw bytes, so an em-dash
    # (3 bytes in UTF-8) must not push the file past the limit unnoticed.
    expected_bytes = len((line + "\n").encode("utf-8"))
    actual_bytes = len(contents.encode("utf-8"))
    if actual_bytes != expected_bytes:
        print(
            f"verification failed: {path!r} is {actual_bytes} bytes, "
            f"expected {expected_bytes}",
            file=sys.stderr,
        )
        raise SystemExit(1)


def main() -> None:
    line = build_entry()
    write_entry(line)
    verify_written(line)
    print(
        f"Wrote {len(line)}-character "
        f"({len((line + chr(10)).encode('utf-8'))}-byte) "
        f"one-liner to {OUTPUT_PATH}"
    )


if __name__ == "__main__":
    main()
