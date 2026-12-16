from pathlib import Path

from year2026.day04.solution import min_instructions
from year2026.utils import read_input


def test_day04():
    lines = read_input(Path(__file__).parent / "sample.txt")
    assert [min_instructions(line) for line in lines] == [3, 2, 5, 4, 1, 1]
