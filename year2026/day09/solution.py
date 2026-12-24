from itertools import pairwise
from pathlib import Path

import networkx as nx

from year2026.utils import read_input

type Loc = tuple[int, int]
type Grid = dict[Loc, str]

PRINT_TIME = {
    "|": 2,
    "-": 3,
    "F": 5,
    "7": 7,
    "L": 11,
    "J": 13,
}

CONNECTION_TO_CHAR: dict[frozenset[str], str] = {
    frozenset(["north", "south"]): "|",
    frozenset(["east", "west"]): "-",
    frozenset(["north", "east"]): "L",
    frozenset(["north", "west"]): "J",
    frozenset(["south", "east"]): "F",
    frozenset(["south", "west"]): "7",
}


def lines_to_grid(lines: list[str]) -> dict[Loc, str]:
    grid: dict[Loc, str] = {}
    for j, line in enumerate(lines):
        for i, c in enumerate(line):
            grid[i, j] = c

    return grid


def find_possible_chars(grid: dict[Loc, str], loc: Loc) -> list[str]:
    if grid[loc] != ".":
        # safeguard
        return []

    # get surrounding characters
    x, y = loc
    north = grid.get((x, y - 1), "#")
    south = grid.get((x, y + 1), "#")
    east = grid.get((x + 1, y), "#")
    west = grid.get((x - 1, y), "#")

    # check if these characters have a trace that force a connection
    surrounding_forced = {
        "north": north in ["|", "F", "7"],
        "south": south in ["|", "L", "J"],
        "east": east in ["-", "J", "7"],
        "west": west in ["-", "F", "L"],
    }

    forced_connections = [k for k, v in surrounding_forced.items() if v]
    if len(forced_connections) > 2:
        # too many surrounding connections, invalid situation
        return []
    if len(forced_connections) == 2:
        # only one possibility
        return [CONNECTION_TO_CHAR[frozenset(forced_connections)]]
    # NOTE if len is 1, you need to force the use of this connection! See below.

    surrounding_possible = {
        "north": north == ".",
        "south": south == ".",
        "east": east == ".",
        "west": west == ".",
    }

    possible_connections = [k for k, v in surrounding_possible.items() if v]

    if len(forced_connections) == 1:
        fc = forced_connections[0]
        pairs = [frozenset([fc, pc]) for pc in possible_connections if pc != fc]
    else:
        pairs = [frozenset(pw) for pw in pairwise(possible_connections)]

    return [CONNECTION_TO_CHAR[frozenset(conn)] for conn in pairs]


def filling_pass(grid: dict[Loc, str]) -> int:
    # returns number of changes
    changes = 0
    for loc, value in grid.items():
        if value != ".":
            continue

        possible_chars = find_possible_chars(grid, loc)
        if len(possible_chars) == 1:
            changes += 1
            grid[loc] = possible_chars[0]

    return changes


def grid_to_console(grid: dict[Loc, str]) -> None:
    xsize = max([loc[0] for loc in grid])
    ysize = max([loc[1] for loc in grid])
    for y in range(ysize + 1):
        print("".join(grid[x, y] for x in range(xsize + 1)))


def calculate_printing_time(grid: dict[Loc, str]) -> int:
    return sum(
        [PRINT_TIME.get(v, 0) * (1 + k[1] + k[0] * 1000) for k, v in grid.items()]
    )


def part1(lines: list[str]) -> int:
    grid = lines_to_grid(lines)

    while filling_pass(grid) > 0:
        pass

    # grid_to_console(grid)

    return calculate_printing_time(grid)


def find_solution(grid: Grid) -> Grid:
    xsize = max([loc[0] for loc in grid]) + 1
    ysize = max([loc[1] for loc in grid]) + 1
    possible_grids: list[Grid] = [grid]

    for y in range(ysize):
        for x in range(xsize):
            if grid[x, y] != ".":
                continue

            new_possible_grids = []
            for pg in possible_grids:
                pc = find_possible_chars(pg, (x, y))
                for ch in pc:
                    new_option = pg.copy()
                    new_option[(x, y)] = ch
                    # if any(
                    #     find_possible_chars(new_option, loc) == []
                    #     for loc in [
                    #         (x + 1, y),
                    #         (x - 1, y),
                    #         (x, y + 1),
                    #         (x, y - 1),
                    #     ]
                    # ):
                    #     continue  # this option breaks surrounding so is invalid

                    new_possible_grids.append(new_option)

            possible_grids = new_possible_grids

    # some possible grids consist of multiple circuits instead of single one...
    valid_grids = [pg for pg in possible_grids if validate_solved_grid(pg)]

    assert len(valid_grids) == 1
    # assert "." not in valid_grids[0].values()
    # grid_to_console(valid_grids[0])
    return valid_grids[0]


def validate_solved_grid(grid: Grid) -> bool:
    # checks whether a grid forms a single connected circuit
    if "." in grid.values():
        raise ValueError("Unsolved grid passed to validation")

    graph = nx.Graph()
    for loc in grid:
        if grid[loc] == "#":
            continue
        graph.add_node(loc)

    for loc, ch in grid.items():
        x, y = loc
        match ch:
            case "|":
                graph.add_edge(loc, (x, y - 1))
                graph.add_edge(loc, (x, y + 1))
            case "-":
                graph.add_edge(loc, (x - 1, y))
                graph.add_edge(loc, (x + 1, y))
            case "F":
                graph.add_edge(loc, (x + 1, y))
                graph.add_edge(loc, (x, y + 1))
            case "7":
                graph.add_edge(loc, (x - 1, y))
                graph.add_edge(loc, (x, y + 1))
            case "L":
                graph.add_edge(loc, (x + 1, y))
                graph.add_edge(loc, (x, y - 1))
            case "J":
                graph.add_edge(loc, (x - 1, y))
                graph.add_edge(loc, (x, y - 1))

    return sum(1 for _ in nx.connected_components(graph)) == 1


def part2(lines: list[str]) -> int:
    grid = lines_to_grid(lines)

    while filling_pass(grid) > 0:
        pass

    solved_grid = find_solution(grid)

    return calculate_printing_time(solved_grid)


if __name__ == "__main__":
    lines = read_input(Path(__file__).with_name("input.txt"))
    print("Part 1 answer:", part1(lines))
    print("Part 2 answer:", part2(lines))
