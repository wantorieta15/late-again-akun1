"""Late Again: Funniest One-Line Excuse -- Akun 1.

One line, 148 characters, in the voice of an employee who is technically
early -- for tomorrow. The joke follows the winning shape for this
bounty: an ordinary moment (arriving at 8:58) turns on one specific,
absurd detail (a clock-in machine on daylight saving from another
continent), and lands on a flat punchline (logged in as yesterday, so
early for tomorrow). First person, deadpan, fresh premise -- no alarm,
no traffic, no pets, no Wi-Fi.

Pure Python standard library only; no network access, no credentials,
no reads outside this repository.

Entry (148 characters):
    I arrived at 8:58, but the clock-in machine was on daylight saving
    from another continent and logged me in as yesterday, so I am early
    for tomorrow.
"""

import os


def build_entry() -> str:
    """Return the entry text: one line, 148 characters."""
    head = "I arrived at 8:58, but the clock-in machine was on daylight saving "
    tail = (
        "from another continent and logged me in as yesterday, "
        "so I am early for tomorrow."
    )
    return head + tail


def _check_entry(text: str) -> None:
    """Mirror the sealed scorer's gate: 1-159 chars, single non-blank line."""
    if not isinstance(text, str):
        raise TypeError("entry must be a string")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if len(text) < 1 or len(text) > 159:
        raise ValueError("entry must be 1-159 characters, got %d" % len(text))
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    text.encode("utf-8")


def main() -> None:
    """Write the entry to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output)."""
    entry = build_entry()
    _check_entry(entry)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(entry)
    os.chmod(path, 0o644)
    print("wrote %s (%d characters)" % (path, len(entry)))


if __name__ == "__main__":
    main()
