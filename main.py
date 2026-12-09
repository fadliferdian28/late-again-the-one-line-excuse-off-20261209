"""Late Again: The One-Line Excuse-Off — entry program.

The whole entry is a single sentence: an excuse for arriving late that
takes the oldest alibi in the book (the alarm) and turns it sideways.
The alarm did its job. The bed, it turns out, is a better negotiator
than any of us expected. The joke works because the failure is not the
clock's — it is the sleeper's, and the sleeper knows it.

The program writes that one sentence to ``entry.txt`` inside the output
directory the grader hands it. Nothing else is written, nothing is read
from the network, and the run is the same every time: one line in,
one file out.
"""

import os
import sys

# The entry: one sentence, 74 characters, an alarm excuse with a twist.
# The alarm went off on time — the bed talked its owner out of getting up.
ENTRY_LINE = "My alarm went off on time, but my bed presented a compelling counteroffer."

MAX_ENTRY_CHARS = 140


def check_entry(line):
    """Refuse to write anything that would fail the competition gate."""
    if not line.strip():
        raise ValueError("entry line is empty or only whitespace")
    if len(line) > MAX_ENTRY_CHARS:
        raise ValueError(
            "entry line is %d characters, over the %d limit"
            % (len(line), MAX_ENTRY_CHARS)
        )
    if line.count(".") != 1 or not line.endswith("."):
        raise ValueError("entry line must be exactly one sentence")


def main():
    try:
        check_entry(ENTRY_LINE)
    except ValueError as exc:
        sys.stderr.write("error: %s\n" % exc)
        return 1

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)

    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY_LINE + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
