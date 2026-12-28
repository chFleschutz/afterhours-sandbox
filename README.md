# textkit

A throwaway sandbox for afterhours trial runs: word counts for text files.

Version 0.2.0 (adds `top_words`, the n most common words of a text).

    python -m textkit FILE [--top N]

From Python, `line_count` in `textkit.lines` counts the lines of a text.

`python scripts/soak.py SECONDS [SEED]` checks `word_count` on random texts for that many seconds; a wrong count ends it with exit code 1.

Trial runs: see afterhours scripts/sandbox.sh.

Trial note 2026-12-22T00:26:24Z.
