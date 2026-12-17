from functools import cache
from pathlib import Path

from year2026.utils import read_input


def solve_for_target(lines: list[str], target: str) -> str:
    locs = {k: v for (k, v) in [line.split(" is ") for line in lines]}

    @cache
    def find(name: str) -> tuple[int, int]:
        spec = locs[name]
        if spec.startswith("at"):
            left, right = spec[3:].split(",")
            return int(left), int(right)

        if spec.startswith("between"):
            left, right = spec.removeprefix("between ").split(" and ")
            locleft = find(left)
            locright = find(right)
            return int((locleft[0] + locright[0]) / 2), int(
                (locleft[1] + locright[1]) / 2
            )

        if spec[0] in ["+", "-"]:
            diff, source = spec.split(" from ")
            dx, dy = diff.split(",")
            locsource = find(source)
            return locsource[0] + int(dx), locsource[1] + int(dy)

        raise NotImplementedError

    return ",".join([str(c) for c in find(target)])


def part1(lines: list[str]) -> str:
    return solve_for_target(lines, "SHOVEL")


def part2(lines: list[str]) -> str:
    return solve_for_target(lines, "X")  # nope we're gonna need to invert instructions


if __name__ == "__main__":
    lines = read_input(Path(__file__).with_name("input.txt"))
    print("Part 1 answer:", part1(lines))
    print("Part 2 answer:", part2(lines))
