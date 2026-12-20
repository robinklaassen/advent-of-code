from pathlib import Path

from year2026.utils import read_input


def parse_input(lines: list[str]) -> tuple[str, int, int]:
    return (
        lines[0].removeprefix("Seed: "),
        int(lines[1].removeprefix("Password start: ")),
        int(lines[2].removeprefix("Password length: ")),
    )


def part1(lines: list[str]) -> str:
    seed, start, length = parse_input(lines)

    the_string = seed
    step = 1

    while len(the_string) < start + length:
        substr = the_string[step - 1 : 2 * step - 1]
        the_string += substr[::-1]
        step += 1

    return the_string[start - 1 : start + length - 1]


def part2(lines: list[str]) -> str: ...


if __name__ == "__main__":
    lines = read_input(Path(__file__).with_name("input.txt"))
    print("Part 1 answer:", part1(lines))
    print("Part 2 answer:", part2(lines))
