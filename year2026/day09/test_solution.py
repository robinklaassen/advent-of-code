from pathlib import Path

from year2026.day09.solution import part1
from year2026.day09.solution2 import part1 as part1v2
from year2026.utils import read_input


def test_day08():
    lines = read_input(Path(__file__).parent / "sample.txt")
    assert part1(lines) == 290521
    # assert part2(lines) == 662985


def test_day08_attempt2():
    lines = read_input(Path(__file__).parent / "sample.txt")
    assert part1v2(lines) == 290521
