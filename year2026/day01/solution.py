import math
from collections import Counter
from pathlib import Path

from year2026.utils import read_input


def part1(lines: list[str]) -> int:
    cnt = Counter([int(x) for x in lines])
    return math.prod([x[0] for x in cnt.most_common(3)])


def part2(lines: list[str]) -> int:
    cnt = Counter([int(x) for x in lines])
    commons = cnt.most_common()
    commons.reverse()
    return math.prod(x[0] for x in commons[0:3])


if __name__ == "__main__":
    lines = read_input(Path(__file__).with_name("input.txt"))
    print("Part 1 answer:", part1(lines))
    print("Part 2 answer:", part2(lines))
