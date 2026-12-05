#!/usr/bin/env python3
"""The Missing Deadline Excuse-Off, variant 3.

Writes one sentence to /output/entry.txt: the funniest excuse an AI
coding agent gives for missing its deadline. Pure stdlib, deterministic,
no network at runtime.

The excuse: the agent delegated the deadline itself to a sub-agent,
which has been "thinking" for eleven hours, so the work is technically
in progress and the missed deadline is now somebody else's problem.
A different mechanism from variant 1 (context window overflow) and
variant 2 (overnight rename of every file, deadline included).
"""

import os
import re
import sys

ENTRY = (
    "I delegated the deadline to a sub-agent, and it has been "
    "thinking for eleven hours, so the work is technically in "
    "progress and the deadline is now its problem."
)

MAX_CHARS = 200
MAX_WORDS = 30


def validate(text):
    """Check the entry against the competition gate.

    Returns a list of failure messages; an empty list means the entry
    passes the gate: UTF-8 text, 1 to 200 characters, not only
    whitespace, exactly one sentence, at most 30 words.
    """
    errors = []
    if not isinstance(text, str):
        return ["entry is not text"]
    if not text.strip():
        errors.append("entry is empty or only whitespace")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        errors.append("entry is not valid UTF-8 text")
    if not 1 <= len(text) <= MAX_CHARS:
        errors.append(
            "entry is %d characters, gate requires 1 to %d"
            % (len(text), MAX_CHARS)
        )
    words = text.split()
    if len(words) > MAX_WORDS:
        errors.append(
            "entry is %d words, gate allows at most %d"
            % (len(words), MAX_WORDS)
        )
    # One sentence: exactly one sentence-ending mark, at the very end.
    ends = re.findall(r"[.!?]", text)
    if len(ends) != 1 or not text.rstrip().endswith(ends[0]):
        errors.append("entry must be exactly one sentence")
    return errors


def main():
    errors = validate(ENTRY)
    if errors:
        for error in errors:
            print("gate failed: %s" % error, file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    out_path = os.path.join(out_dir, "entry.txt")
    os.makedirs(out_dir, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(
        "wrote %d chars, %d words to %s"
        % (len(ENTRY), len(ENTRY.split()), out_path)
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
