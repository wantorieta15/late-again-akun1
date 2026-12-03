"""Late Again: Funniest One-Line Excuse -- Akun 1 (text revision, 3 Des 2026).

Staccato rewrite of the clock-in-machine excuse, following the Top 1
one-liner formula measured from real winners: 94-146 characters, three
short sentences (setup -> beat -> punch), the punch in the final clause
with nothing explained after it, one hyper-specific detail (8:58, Sydney
time), zero em-dashes, and an escalation chain (on time -> wrong
continent's clock -> logged as yesterday -> early for tomorrow).

Standard library only. No network, no credentials, no file reads
outside this repository.

Entry (117 characters, 3 sentences):
    I arrived at 8:58. The clock-in machine was on Sydney time. It logged
    me in as yesterday, so I am early for tomorrow.
"""

import os

MAX_CHARS = 159
TARGET_MIN = 94
TARGET_MAX = 146

# Three beats, in order: setup, beat, punch. Kept as a list of complete
# sentences so the staccato rhythm is visible in the source itself.
SENTENCES = [
    "I arrived at 8:58.",
    "The clock-in machine was on Sydney time.",
    "It logged me in as yesterday, so I am early for tomorrow.",
]


def compose_entry():
    """Join the three beats into the single entry line."""
    return " ".join(sentence for sentence in SENTENCES)


def validate_entry(text):
    """Check the scorer's shape gate plus the Top 1 formula checklist."""
    if not isinstance(text, str):
        raise TypeError("entry must be a string")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError(
            "entry must be 1-%d characters, got %d" % (MAX_CHARS, len(text))
        )
    if not TARGET_MIN <= len(text) <= TARGET_MAX:
        raise ValueError(
            "entry should be %d-%d characters for the formula, got %d"
            % (TARGET_MIN, TARGET_MAX, len(text))
        )
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    sentences = [part for part in text.split(".") if part.strip()]
    if len(sentences) != 3:
        raise ValueError("entry must be exactly 3 sentences, got %d" % len(sentences))
    if text.count("\u2014") > 1:
        raise ValueError("entry must use at most one em-dash")
    if not text.rstrip().endswith("tomorrow."):
        raise ValueError("punch must be the final clause")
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
