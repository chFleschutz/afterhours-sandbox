"""`python -m textkit FILE`: prints the file's word count."""

import argparse
import sys

from textkit.words import word_count


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="textkit")
    parser.add_argument("file")
    args = parser.parse_args(argv)
    with open(args.file, encoding="utf-8") as handle:
        print(word_count(handle.read()))
    return 0


if __name__ == "__main__":
    sys.exit(main())
