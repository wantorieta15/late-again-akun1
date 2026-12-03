"""Late Again: Funniest One-Line Excuse -- Akun 1 (revised edition).

A deadpan one-liner about a clock-in machine with the wrong continent's
daylight saving, so the narrator is technically early -- for tomorrow.
The entry is assembled from five fragments by a small builder class and
validated against the scorer's shape gate (one line, 1-159 characters)
before it is written out.

Standard library only. No network, no credentials, no file reads
outside this repository.

Entry (148 characters):
    I arrived at 8:58, but the clock-in machine was on daylight saving
    from another continent and logged me in as yesterday, so I am early
    for tomorrow.
"""

import os

MAX_CHARS = 159


class ExcuseBuilder:
    """Collect fragments in order and join them into the entry line."""

    def __init__(self):
        self._fragments = []

    def add(self, fragment):
        self._fragments.append(fragment)
        return self

    def build(self):
        return "".join(self._fragments)


def compose_entry():
    """Assemble the entry from its five fragments."""
    builder = ExcuseBuilder()
    builder.add("I arrived at 8:58, but the ")
    builder.add("clock-in machine was on daylight ")
    builder.add("saving from another continent and ")
    builder.add("logged me in as yesterday, so I am ")
    builder.add("early for tomorrow.")
    return builder.build()


def validate_entry(text):
    """Mirror the sealed scorer's gate: 1-159 chars, single non-blank line."""
    if not isinstance(text, str):
        raise TypeError("entry must be a string")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError(
            "entry must be 1-%d characters, got %d" % (MAX_CHARS, len(text))
        )
    for bad in ("\n", "\r"):
        if bad in text:
            raise ValueError("entry must be a single line")
    text.encode("utf-8")


def main():
    """Write the entry to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output)."""
    entry = compose_entry()
    validate_entry(entry)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    handle = open(path, "w", encoding="utf-8", newline="")
    try:
        handle.write(entry)
    finally:
        handle.close()
    os.chmod(path, 0o644)
    print("wrote %s (%d characters)" % (path, len(entry)))


if __name__ == "__main__":
    main()
