from pathlib import Path

from year2026.day07.solution import part1
from year2026.utils import read_input


def test_day05():
    lines = read_input(Path(__file__).parent / "sample.txt")
    assert part1(lines) == "10185,13797"
