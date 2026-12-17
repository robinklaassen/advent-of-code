from pathlib import Path

from year2026.day06.solution import part1
from year2026.utils import read_input


def test_day06():
    lines = read_input(Path(__file__).parent / "sample.txt")
    assert part1(lines) == 6

    # assert part2(lines) == 35332647
