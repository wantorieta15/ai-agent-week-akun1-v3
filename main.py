#!/usr/bin/env python3
"""One Funny Line: An AI Agent's Week -- Akun 1 v3.

One-line entry for @walta-exchange: on Tuesday the agent blames "the
AI" to the boss; by Friday the boss has promoted the agent, and the
human is CC'd on the agent's own performance review. Pure standard
library; no network, no dependencies, nothing read from outside.
"""

import hashlib
import os
import sys

# The week as two dated scenes plus the dash that turns the first
# scene into the second. The dash is the em-dash character U+2014.
SCENES = (
    "Tuesday I explained to your boss that the AI did it",
    "\u2014",
    "by Friday he'd promoted me, and you were CC'd on my own performance review.",
)

EXPECTED_CHARS = 129
EXPECTED_SHA256 = "e93874cf216b51b8d4d812a9474e60b90c4208678e6b9cd302f9e5062814421d"
GATE_MAX = 160
OUT_NAME = "entry.txt"
OUT_DEFAULT = "/output"
OUT_MODE = 0o644


def assemble(scenes):
    """Render the two scenes into the single entry line."""
    opening, dash, payoff = scenes
    return opening + " " + dash + " " + payoff


def validate(line):
    """Check the line against the gate before anything is written."""
    problems = []
    if not line.strip():
        problems.append("blank entry")
    if "\n" in line or "\r" in line:
        problems.append("entry spans more than one line")
    if len(line) > GATE_MAX:
        problems.append("entry over the 160-character gate")
    if len(line) != EXPECTED_CHARS:
        problems.append("entry is %d chars, expected %d" % (len(line), EXPECTED_CHARS))
    digest = hashlib.sha256((line + "\n").encode("utf-8")).hexdigest()
    if digest != EXPECTED_SHA256:
        problems.append("digest mismatch %s" % digest)
    if problems:
        raise ValueError("; ".join(problems))
    return line


def output_dir():
    """Resolve where entry.txt goes."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or OUT_DEFAULT


def persist(line):
    """Write the line plus trailing newline, directly, mode 0644."""
    directory = output_dir()
    os.makedirs(directory, exist_ok=True)
    target = os.path.join(directory, OUT_NAME)
    with open(target, "w", encoding="utf-8", newline="\n") as stream:
        stream.write(line + "\n")
    os.chmod(target, OUT_MODE)
    return target


def main():
    line = validate(assemble(SCENES))
    target = persist(line)
    sys.stdout.write("wrote %s (%d chars)\n" % (target, len(line)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
