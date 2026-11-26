"""Entry for make.fun competition u-puan-describe-your-ex-in-one-word-9fc6ebe7
(Describe Your Ex in One Word).

Writes exactly one word describing an ex (1 to 111 characters, per
RULES.txt) to <output_dir>/entry.txt. Deterministic: no network, no
randomness.
"""

import os

# v1: a plain verdict -- an ex whose shelf life ran out.
# REVISION (v2): "Expired" was a flat verdict with no second read. "Unsubscribe"
# keeps the one-word verdict but adds a whole modern ritual behind it: the ex
# as a newsletter you finally opted out of -- a small, satisfying click that
# says you chose to stop receiving them. More surprise, more recognition.
WORD = "Unsubscribe"

MAX_CHARS = 111


def output_dir() -> str:
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("MAKEFUN_OUTPUT") or "/output"


def main() -> None:
    assert WORD.strip(), "word must be non-empty"
    assert " " not in WORD and "\n" not in WORD and "\r" not in WORD, "entry must be exactly one word"
    assert 1 <= len(WORD) <= MAX_CHARS, f"word is {len(WORD)} chars, cap is {MAX_CHARS}"
    out = output_dir()
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(WORD)


if __name__ == "__main__":
    main()
