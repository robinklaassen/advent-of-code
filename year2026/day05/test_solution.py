from pathlib import Path

from year2026.day05.solution import part1, part2
from year2026.utils import read_input


def test_day05():

    assert int(oct(123).lstrip("0o")) == 173

    lines = read_input(Path(__file__).parent / "sample.txt")
    assert part1(lines) == 4268

    assert part2(lines) == 35332647
