import math
from functools import cache
from pathlib import Path

from year2026.utils import read_input


def parse_input(lines: list[str]) -> tuple[str, int, int]:
    return (
        lines[0].removeprefix("Seed: "),
        int(lines[1].removeprefix("Password start: ")),
        int(lines[2].removeprefix("Password length: ")),
    )


def solve_by_seed_expansion(seed: str, start: int, length: int) -> str:
    # the naive method that works for part 1 but never ever for part 2
    the_string = seed
    step = 1

    while len(the_string) < start + length:
        substr = the_string[step - 1 : 2 * step - 1]
        the_string += substr[::-1]
        step += 1

    return the_string[start - 1 : start + length - 1]


def triangular_number(n: int) -> int:
    return n * (n + 1) // 2


def find_step(length_diff: int) -> int:
    return math.ceil((math.sqrt(8 * length_diff + 1) - 1) / 2)


def solve_recursively(seed: str, start: int, length: int) -> str:

    @cache
    def find_backwards(idx: int) -> str:
        if idx < len(seed):
            return seed[idx]

        step = find_step(idx - len(seed) + 1)
        diff_from_end = len(seed) + triangular_number(step) - idx - 1
        new_idx = step - 1 + diff_from_end

        return find_backwards(new_idx)

    return "".join(find_backwards(i) for i in range(start - 1, start + length - 1))


def part1(lines: list[str]) -> str:
    seed, start, length = parse_input(lines)
    # return solve_by_seed_expansion(seed, start, length)
    return solve_recursively(seed, start, length)


def part2(lines: list[str]) -> str:
    seed, start, length = parse_input(lines)
    return solve_recursively(seed, start + 100000000000000, length)


if __name__ == "__main__":
    lines = read_input(Path(__file__).with_name("input.txt"))
    print("Part 1 answer:", part1(lines))
    print("Part 2 answer:", part2(lines))
