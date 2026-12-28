import random
import re
import subprocess
import sys
from pathlib import Path

from scripts import soak

SCRIPT = Path(soak.__file__)


def test_a_one_second_run_finds_nothing_wrong():
    run = subprocess.run(
        [sys.executable, str(SCRIPT), "1"], capture_output=True, text=True, timeout=60
    )
    assert run.returncode == 0, run.stdout + run.stderr
    first, last = run.stdout.splitlines()
    assert re.fullmatch(r"soak: seed \d+", first)
    assert re.fullmatch(r"soak: [1-9]\d* texts, 0 wrong", last)


def test_a_wrong_count_prints_the_text_and_returns_1(monkeypatch, capsys):
    seen = []

    def wrong(text: str) -> int:
        seen.append(text)
        return -1

    monkeypatch.setattr(soak, "word_count", wrong)
    assert soak.main(["1", "7"]) == 1
    out = capsys.readouterr().out
    assert out.startswith("soak: seed 7\n")
    assert out.endswith(f"{seen[0]!r}\n")
    assert len(seen) == 1


def test_prints_the_texts_so_far_at_each_interval(monkeypatch, capsys):
    monkeypatch.setattr(soak, "REPORT_SECONDS", 0.3)
    assert soak.main(["1", "7"]) == 0
    lines = capsys.readouterr().out.splitlines()
    reports = lines[1:-1]
    assert 1 <= len(reports) <= 3
    assert all(re.fullmatch(r"soak: \d+ texts so far", line) for line in reports)


def test_a_seed_repeats_the_texts():
    def texts(seed: int) -> list[str]:
        rng = random.Random(seed)
        return [soak.random_text(rng, 20) for _ in range(5)]

    assert texts(7) == texts(7)
    assert texts(7) != texts(8)


def test_random_word_is_one_word():
    rng = random.Random(1)
    words = [soak.random_word(rng) for _ in range(500)]
    assert all(re.fullmatch(r"[A-Za-z0-9]+('[A-Za-z0-9]+)?", word) for word in words)
    assert any("'" in word for word in words)


def test_random_gap_separates_words():
    rng = random.Random(1)
    gaps = [soak.random_gap(rng) for _ in range(500)]
    assert all(re.fullmatch(r"[^A-Za-z0-9']+", gap) for gap in gaps)


def test_random_text_with_no_words_has_only_gaps():
    rng = random.Random(1)
    assert all(re.fullmatch(r"[^A-Za-z0-9']*", soak.random_text(rng, 0)) for _ in range(100))
