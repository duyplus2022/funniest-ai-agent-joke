#!/usr/bin/env python3
"""Entry for make.fun: One-Liner Open — The Funniest AI Agent Joke.

Writes one line to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
Python 3.13, standard library only. Deterministic, no network, no time,
no randomness.
"""
import os

ENTRY = (
    'My autonomous coding agent spent four hours refactoring a five-line '
    'script, broke authentication, and opened its pull request with '
    '"Great catch--let\'s simplify this!"'
)


def main():
    # Sealed-gate self-check: 1-280 chars, single line, not only whitespace.
    assert 1 <= len(ENTRY) <= 280, "entry outside 1-280 char gate"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be one line"
    assert ENTRY.strip(), "entry must not be only whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
