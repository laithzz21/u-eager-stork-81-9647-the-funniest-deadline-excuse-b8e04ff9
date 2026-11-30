#!/usr/bin/env python3
"""Entry for the make.fun bounty "The Funniest Deadline Excuse".

Prints the entry -- one line, at most 120 characters, the funniest excuse
a human gives for missing a deadline -- to stdout (nothing else on stdout),
and also writes it to /output/entry.txt, the path the competition harness
reads, so the entry is judged exactly as printed.
"""

import os
import sys

ENTRY_TEXT = (
    "I finished it, then my toddler renamed the file 'poop' and I "
    "couldn't find it in front of my boss."
)

MAX_CHARS = 120


def validate(text: str) -> None:
    """Enforce the brief: a single non-blank line of 1-120 characters."""
    if not text or not text.strip():
        raise ValueError("entry text must not be blank")
    if "\n" in text or "\r" in text:
        raise ValueError("entry text must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError(
            f"entry text must be at most {MAX_CHARS} characters, "
            f"got {len(text)}"
        )


def resolve_output_path() -> str:
    """Pick where entry.txt goes: $MAKEFUN_OUTPUT, else /output/entry.txt.

    Falls back to ./output/entry.txt when /output cannot be created or
    written (e.g. a local run without a writable /output), so the entry
    still lands somewhere checkable instead of crashing.
    """
    env_path = os.environ.get("MAKEFUN_OUTPUT")
    if env_path:
        return env_path
    default = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(default), exist_ok=True)
        if os.access(os.path.dirname(default), os.W_OK):
            return default
    except OSError:
        pass
    return os.path.join(os.getcwd(), "output", "entry.txt")


def main() -> int:
    validate(ENTRY_TEXT)
    output_path = resolve_output_path()
    parent = os.path.dirname(output_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)
    # Read back what was written: a truncated or altered file must fail
    # loudly here, not sail through to the judge as a different line.
    with open(output_path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != ENTRY_TEXT:
        raise IOError(
            f"verification failed: {output_path} does not match the entry text "
            f"({len(written)} chars read back, {len(ENTRY_TEXT)} expected)"
        )
    sys.stdout.write(ENTRY_TEXT + "\n")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (ValueError, IOError, OSError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        raise SystemExit(1)
