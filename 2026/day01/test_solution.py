from pathlib import Path

from day01.solution import part1, part2
from utils import read_input


def test_day01():
    sample = read_input(Path(__file__).with_name("sample.txt"))
    assert part1(sample) == 186276
    assert part2(sample) == 193050
