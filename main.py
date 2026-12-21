"""Santa's Late Delivery Excuse.

A tiny entry for a make.fun competition: when run, this program
writes one funny line -- Santa's excuse for a late Christmas
delivery -- to the file the grader reads, /output/entry.txt.

The gate for the competition asks for UTF-8 text of 1 to 140
characters that is not only white space, so the line below is
kept short, on a single line, and checked before it is written.
"""

import os
import sys

# The excuse itself, in Santa's own frazzled voice, said at the
# door with the parcel in his arms. The setup is the modern
# doorbell every house now has; the turn is Santa himself
# failing its robot check on the one subject he should know.
# It is kept as one plain string so what lands in entry.txt is
# exactly this line and nothing else.
EXCUSE = (
    "Sorry I'm late, dear \u2014 your doorbell made me prove "
    "I'm not a robot, and I kept failing the sleigh pictures."
)

# The grader reads this path. An environment override is allowed
# only so the program can be tested locally without touching
# the real output folder; with no override set, the default
# below is always used.
DEFAULT_OUTPUT_PATH = "/output/entry.txt"
OUTPUT_ENV_VAR = "ENTRY_OUTPUT_PATH"


def output_path():
    """Return where the entry text should be written."""
    override = os.environ.get(OUTPUT_ENV_VAR, "").strip()
    if override:
        return override
    return DEFAULT_OUTPUT_PATH


def check_excuse(text):
    """Check the line against the competition gate.

    The text must be a single line of 1 to 140 characters and
    must not be only white space. Raising here, rather than
    writing a bad file, keeps a broken edit from silently
    producing an invalid entry.
    """
    if "\n" in text or "\r" in text:
        raise ValueError("excuse must be a single line")
    if text != text.strip():
        raise ValueError("excuse must not start or end with white space")
    if not text.strip():
        raise ValueError("excuse must not be only white space")
    if not 1 <= len(text) <= 140:
        raise ValueError("excuse must be 1 to 140 characters")
    return text


def main():
    """Write the excuse to the output file and report success."""
    text = check_excuse(EXCUSE)
    path = output_path()
    folder = os.path.dirname(os.path.abspath(path))
    os.makedirs(folder, exist_ok=True)
    # Write UTF-8 with no trailing newline, so the file holds
    # exactly the one line the judge is meant to read.
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    print(f"Wrote {len(text)} characters to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
