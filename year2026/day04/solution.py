import textwrap
from pathlib import Path

from year2026.utils import read_input


def check_string_cost(line: str, cost: int) -> bool:
    segments = textwrap.wrap(line, cost)
    segments[-1] = segments[-1].ljust(
        cost, "?"
    )  # pad last segment to avoid index errors

    for i in range(cost):
        chars = {segment[i] for segment in segments}
        chars.discard("?")
        if len(chars) > 1:
            return False

    return True


def min_instructions(line: str) -> int:
    for cost in range(1, len(line) + 1):
        if check_string_cost(line, cost):
            return cost

    raise NotImplementedError("Should never reach here")


def part1(lines: list[str]) -> int:
    return sum(min_instructions(line) for line in lines)


def part2(lines: list[str]) -> int:
    return min_instructions("".join(lines))


if __name__ == "__main__":
    lines = read_input(Path(__file__).with_name("input.txt"))
    print("Part 1 answer:", part1(lines))
    print("Part 2 answer:", part2(lines))
