from pathlib import Path

from year2026.day08.solution import part1, part2
from year2026.utils import read_input


def test_day08():
    lines = read_input(Path(__file__).parent / "sample.txt")
    assert part1(lines) == "dceacbed"
    assert part2(lines) == "edebcaac"
