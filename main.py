"""Write the "The 2024 TODO Alibi" bounty entry to /output/entry.txt.

The text is fixed by the coordinator, so the script is fully deterministic:
same input every run, no arguments, no network, standard library only.
"""

import os

# Final entry text, adopted verbatim from coordinator calibration (54 chars).
ENTRY_TEXT = "Fixing it needed a subagent; the subagent left a TODO."

MAX_CHARS = 200
OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def validate(text, max_chars=MAX_CHARS):
    """Reject anything that could not be submitted as a valid bounty entry."""
    if not text:
        raise ValueError("entry text must be non-empty")
    if "\n" in text or "\r" in text:
        raise ValueError("entry text must be a single line")
    if len(text) > max_chars:
        raise ValueError(
            "entry text is %d chars, limit is %d" % (len(text), max_chars)
        )


def write_entry(text, path):
    """Create the output directory and write text exactly, no trailing newline."""
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)


def main():
    validate(ENTRY_TEXT)
    write_entry(ENTRY_TEXT, OUTPUT_PATH)


if __name__ == "__main__":
    main()
