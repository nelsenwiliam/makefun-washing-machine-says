"""Washing machine one-liner for make.fun.

Writes exactly one first-person line, in the washing machine's voice,
to entry.txt. Pure standard library, deterministic, no network, no
randomness: the same line on every run.
"""

import os
import sys

# The chosen line (73 characters, within the 1-280 gate).
# Smug confidant: only a washing machine spins at 1,200 rpm and
# shares a laundry room with a dryer it could gossip to.
LINE = "I've spun your secrets at 1,200 rpm and never once gossiped to the dryer."

MAX_CHARS = 280


def resolve_output_dir():
    """Pick the first writable output directory.

    Tries MAKEFUN_OUTPUT_DIR first, then /output, then out/,
    each guarded so a failure falls through to the next.
    """
    candidates = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        candidates.append(env_dir)
    candidates.append("/output")
    candidates.append("out")
    for candidate in candidates:
        try:
            os.makedirs(candidate, exist_ok=True)
            probe = os.path.join(candidate, ".makefun_write_probe")
            with open(probe, "w", encoding="utf-8") as handle:
                handle.write("")
            os.remove(probe)
            return candidate
        except OSError:
            continue
    raise OSError("no writable output directory found")


def validate(line):
    """Gate: one non-blank line of 1 to 280 characters."""
    if not line or not line.strip():
        raise ValueError("entry must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError("entry is %d chars, over the %d limit" % (len(line), MAX_CHARS))
    return line


def main():
    line = validate(LINE)
    out_dir = resolve_output_dir()
    path = os.path.join(out_dir, "entry.txt")
    # No trailing newline: the file holds exactly the one line.
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(line)
    return path


if __name__ == "__main__":
    written = main()
    print("wrote %s (%d chars)" % (written, len(LINE)))
    sys.exit(0)
