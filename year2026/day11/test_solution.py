from pathlib import Path

from year2026.day11.solution import part1, part2
from year2026.utils import read_input


def test_day11():
    lines = read_input(Path(__file__).parent / "sample.txt")
    assert part1(lines) == 3545
    assert part2(lines) == 40
