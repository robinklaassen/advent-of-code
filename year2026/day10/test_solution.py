from pathlib import Path

from year2026.day10.solution import part1, part2_per_region
from year2026.utils import generate_sections, read_input


def test_day08():
    lines = read_input(Path(__file__).parent / "sample.txt")
    assert part1(lines) == 48384

    assert [part2_per_region(region) for region in generate_sections(lines)] == [
        21,
        16,
        34,
    ]
