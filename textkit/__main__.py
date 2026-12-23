"""`python -m textkit FILE [--top N]`: prints the file's word count.

With `--top N`, the `N` most common words follow, one per line as `<word> <count>`.
A file that can't be read is reported on stderr, with exit code 2.
"""

import argparse
import sys

from textkit.words import top_words, word_count


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="textkit")
    parser.add_argument("file")
    parser.add_argument(
        "--top", type=int, default=0, metavar="N", help="prints the N most common words"
    )
    args = parser.parse_args(argv)
    try:
        with open(args.file, encoding="utf-8") as handle:
            text = handle.read()
    except OSError as error:
        parser.error(f"can't read {args.file}: {error.strerror or error}")
    except UnicodeDecodeError:
        parser.error(f"can't read {args.file}: not UTF-8 text")
    print(word_count(text))
    for word, count in top_words(text, args.top):
        print(word, count)
    return 0


if __name__ == "__main__":
    sys.exit(main())
