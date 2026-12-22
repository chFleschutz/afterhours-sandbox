"""`python -m textkit FILE [--top N]`: prints the file's word count.

With `--top N`, the count is followed by the `N` most common words, one per
line as `<word> <count>`.
"""

import argparse
import sys

from textkit.words import top_words, word_count


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="textkit")
    parser.add_argument("file")
    parser.add_argument(
        "--top",
        type=int,
        metavar="N",
        help="also print the N most common words with their counts",
    )
    args = parser.parse_args(argv)
    if args.top is not None and args.top < 0:
        parser.error("--top: N must not be negative")
    with open(args.file, encoding="utf-8") as handle:
        text = handle.read()
    print(word_count(text))
    if args.top is not None:
        for word, count in top_words(text, args.top):
            print(f"{word} {count}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
