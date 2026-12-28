"""`python scripts/soak.py SECONDS [SEED]`: checks `word_count` on random texts.

For `SECONDS` seconds it builds texts from a known number of words and checks
that `word_count` gives that number. The seed is printed first; giving it as
`SEED` repeats the run's texts in the same order. A wrong count prints the text
and ends with exit code 1.

The texts keep to what `word_count` supports today: ASCII words, with
apostrophes only inside them (see issue #12).
"""

import argparse
import random
import string
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from textkit.words import word_count  # noqa: E402

REPORT_SECONDS = 60
MAX_WORDS = 200

_LETTERS = string.ascii_letters + string.digits
_SPACES = (" ", "  ", "\t", "\n", "\r\n", "\n\n")
_PUNCTUATION = "".join(c for c in string.punctuation if c != "'")


def random_word(rng: random.Random) -> str:
    """A word of ASCII letters and digits, now and then with an inner apostrophe."""
    word = "".join(rng.choices(_LETTERS, k=rng.randint(1, 12)))
    if len(word) > 1 and rng.random() < 0.1:
        cut = rng.randint(1, len(word) - 1)
        word = f"{word[:cut]}'{word[cut:]}"
    return word


def random_gap(rng: random.Random) -> str:
    """One to four spaces, line breaks and punctuation marks; never empty."""
    return "".join(
        rng.choice(_SPACES if rng.random() < 0.6 else _PUNCTUATION)
        for _ in range(rng.randint(1, 4))
    )


def random_text(rng: random.Random, words: int) -> str:
    """A text of exactly `words` words, sometimes with a gap at either end."""
    text = random_word(rng) if words else ""
    for _ in range(words - 1):
        text += random_gap(rng) + random_word(rng)
    if rng.random() < 0.5:
        text = random_gap(rng) + text
    if rng.random() < 0.5:
        text += random_gap(rng)
    return text


def soak(seconds: float, seed: int) -> int:
    """Checks random texts for `seconds` seconds; the exit code."""
    print(f"soak: seed {seed}", flush=True)
    rng = random.Random(seed)
    start = time.monotonic()
    next_report = start + REPORT_SECONDS
    texts = 0
    while (now := time.monotonic()) < start + seconds:
        if now >= next_report:
            print(f"soak: {texts} texts so far", flush=True)
            next_report += REPORT_SECONDS
        words = rng.randint(0, MAX_WORDS)
        text = random_text(rng, words)
        texts += 1
        counted = word_count(text)
        if counted != words:
            print(f"soak: text {texts} has {words} words, word_count gave {counted}:")
            print(repr(text), flush=True)
            return 1
    print(f"soak: {texts} texts, 0 wrong", flush=True)
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="soak.py")
    parser.add_argument("seconds", type=float, metavar="SECONDS")
    parser.add_argument("seed", type=int, nargs="?", metavar="SEED")
    args = parser.parse_args(argv)
    seed = random.randrange(2**32) if args.seed is None else args.seed
    return soak(args.seconds, seed)


if __name__ == "__main__":
    sys.exit(main())
