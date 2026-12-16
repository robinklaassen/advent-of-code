from collections import Counter
from pathlib import Path

from year2026.utils import read_input

WAYPOINTS = {
    "r": 0,
    "o": 1,
    "y": 2,
    "g": 3,
    "b": 4,
    "v": 5,
}


def part1(line: str) -> int:
    pos = "r"
    steps = 0
    for new_pos in line:
        s = WAYPOINTS[new_pos] - WAYPOINTS[pos]
        s = s + 6 if s <= 0 else s
        steps += s
        pos = new_pos
    return steps


def part2(line: str) -> int:
    steps = 0
    extra_step = 0
    cnt = Counter(line)
    if "r" in line:
        steps += cnt["r"] * 6

    for ch in ["v", "b", "g", "y", "o"]:
        if ch in line:
            steps += cnt[ch] * 6 - 1 - extra_step
            extra_step = 0
        else:
            extra_step += 1

    return steps


if __name__ == "__main__":
    lines = read_input(Path(__file__).with_name("input.txt"))
    print("Part 1 answer:", part1(lines[0]))
    print("Part 2 answer:", part2(lines[0]))
