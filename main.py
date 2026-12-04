#!/usr/bin/env python3
"""The Missing Deadline Excuse-Off -- make.fun entry.

The program writes one sentence -- the excuse an AI coding agent
gives for missing its deadline -- to /output/entry.txt and prints it.
Deterministic, Python standard library only, no network access.
"""

LINE = (
    "I was on schedule until my linter picked a fight with my formatter, "
    "and I have spent three days mediating a war between two programs "
    "I wrote myself."
)

OUT_DIR = "/output"
OUT_PATH = "/output/entry.txt"


def entry_text():
    return LINE


def describe(text):
    """One short line about the entry, for the run log."""
    words = text.split()
    return f"{len(text)} characters, {len(words)} words, one sentence."


def main():
    import os

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", OUT_DIR)
    out_path = os.path.join(out_dir, "entry.txt")

    # Gate guard: one sentence, 1 to 200 UTF-8 characters, at most
    # 30 words, not only whitespace. The line must be an excuse an AI
    # coding agent gives for missing a deadline.
    text = entry_text()
    assert text.strip(), "entry must not be blank"
    assert 1 <= len(text) <= 200, "entry must be 1-200 characters"
    assert len(text.split()) <= 30, "entry must be at most 30 words"
    assert "\n" not in text, "entry must be a single line"
    assert text.count(".") == 1 and text.endswith("."), (
        "entry must be exactly one sentence"
    )
    assert "deadline" in text.lower() or "schedule" in text.lower(), (
        "entry must be about a missed deadline"
    )

    os.makedirs(out_dir, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as file:
        file.write(text)
    print(text)
    print(describe(text))


if __name__ == "__main__":
    main()
