"""Write one word summing up Monday to entry.txt.

Standard library only. Deterministic: the same word on every run, with no
network access and no randomness.

The word was picked from six drafted candidates against the judge brief:
a single word about Monday, landing a feeling at once, fresh rather than
the first obvious word, with wit, and working on its own. "Relapse" won:
Monday as falling straight back into the workweek after two days clean.
"""

import os

WORD = "Relapse"


def main() -> None:
    # Strict single-token validation: exactly one word, no spaces, no
    # leading/trailing whitespace, no newline content beyond the word.
    # The gate requires 1-16 UTF-8 characters, not only whitespace.
    if not 1 <= len(WORD) <= 16:
        raise ValueError("word must be 1-16 characters")
    if WORD != WORD.strip() or any(ch.isspace() for ch in WORD):
        raise ValueError("word must be a single token with no whitespace")
    if len(WORD.split()) != 1:
        raise ValueError("word must be exactly one token")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(WORD)


if __name__ == "__main__":
    main()
