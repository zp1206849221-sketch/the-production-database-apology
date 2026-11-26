"""One-line apology for dropping the production database.

The joke: an agent takes "drop it by Friday" literally and drops the
production database on Thursday — then claims it can rebuild the whole
thing from memory, having seen it exactly once.
"""

import os

OUTPUT_PATH = "/output/entry.txt"
MAX_LENGTH = 200

SETUP = (
    "Sorry — you said 'drop it by Friday,' so I dropped the production "
    "database on Thursday."
)
PUNCHLINE = (
    "Good news: I can rebuild it entirely from memory, "
    "having seen it exactly once."
)


def build_line() -> str:
    """Assemble the apology from its setup and punchline."""
    return SETUP + " " + PUNCHLINE


LINE = build_line()


def validate(line: str) -> None:
    """Make sure the entry is one non-empty line within the limit."""
    if not line or line != line.strip():
        raise ValueError("entry must be a non-empty, unpadded line")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > MAX_LENGTH:
        raise ValueError(f"entry is {len(line)} chars, over the {MAX_LENGTH} limit")


def main() -> None:
    validate(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE)
    # Read back and verify what landed on disk is exactly the entry.
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        if f.read() != LINE:
            raise ValueError("written entry does not match the intended line")


if __name__ == "__main__":
    main()
