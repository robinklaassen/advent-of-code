from pathlib import Path

from year2026.utils import lines_as_dict, read_input


def part1(lines: list[str]) -> int:
    squares = 0

    map_ = lines_as_dict(lines)
    tree_positions = [k for k, v in map_.items() if v == "#"]

    for i, j in tree_positions:
        trees_to_right = [t for t in tree_positions if t[0] > i and t[1] == j]
        for ii, jj in trees_to_right:
            dx = dy = ii - i
            if (i, j + dy) in tree_positions and (i + dx, j + dy) in tree_positions:
                squares += 1

    return squares


def part2(lines: list[str]) -> int:
    squares = 0

    map_ = lines_as_dict(lines)
    tree_positions = [k for k, v in map_.items() if v == "#"]

    for i, j in tree_positions:
        # now with rotation, take trees to right but also allow down
        # TODO inefficient, can exclude more trees! but works on my machine
        trees_to_right = [t for t in tree_positions if t[0] > i and t[1] >= j]
        for ii, jj in trees_to_right:
            dx = ii - i
            dy = jj - j
            if (i - dy, j + dx) in tree_positions and (
                i + dx - dy,
                j + dx + dy,
            ) in tree_positions:
                squares += 1

    return squares


if __name__ == "__main__":
    lines = read_input(Path(__file__).with_name("input.txt"))
    print("Part 1 answer:", part1(lines))
    print("Part 2 answer:", part2(lines))
