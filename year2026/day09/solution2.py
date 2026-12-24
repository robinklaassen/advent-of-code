from itertools import pairwise
from pathlib import Path

from year2026.directions import (
    REVERSE_DIRECTION,
    translate_position,
)
from year2026.directions import StraightDirection as Dir
from year2026.grid import Grid2D
from year2026.utils import read_input

type Loc = tuple[int, int]

TRACE_CONNECTIONS: dict[str, list[Dir]] = {
    "-": [Dir.LEFT, Dir.RIGHT],
    "|": [Dir.UP, Dir.DOWN],
    "F": [Dir.RIGHT, Dir.DOWN],
    "7": [Dir.LEFT, Dir.DOWN],
    "L": [Dir.RIGHT, Dir.UP],
    "J": [Dir.LEFT, Dir.UP],
}

TRACE_PRINT_TIME = {
    "|": 2,
    "-": 3,
    "F": 5,
    "7": 7,
    "L": 11,
    "J": 13,
}


class Mainboard(Grid2D):
    def possible_traces(self, loc: Loc) -> list[str]:
        if self.get(loc) != ".":
            return []  # do not analyze locations that cannot be filled

        surrounding_traces = {d: self.get(translate_position(loc, d), "#") for d in Dir}

        forced_connections = {
            d
            for d in Dir
            if REVERSE_DIRECTION[d] in TRACE_CONNECTIONS.get(surrounding_traces[d], [])
        }
        if len(forced_connections) > 2:
            raise ValueError("Too many forced connections")
        if len(forced_connections) == 2:
            return [
                k for k, v in TRACE_CONNECTIONS.items() if set(v) == forced_connections
            ]

        possible_connections = {d for d in Dir if surrounding_traces[d] == "."}
        if len(forced_connections) + len(possible_connections) < 2:
            return []  # no options

        if len(forced_connections) == 1:
            fc = next(iter(forced_connections))
            pairs = [{fc, pc} for pc in possible_connections]
        else:
            pairs = [set(x) for x in pairwise(possible_connections)]

        return [k for k, v in TRACE_CONNECTIONS.items() if set(v) in pairs]

    def trace_connections(self, starting_loc: Loc, starting_dir: Dir) -> Loc:
        # trace a connection to the next open end (damaged trace)
        next_loc = starting_loc
        next_dir = starting_dir
        while True:
            next_loc = translate_position(next_loc, next_dir)
            if self[next_loc] == ".":
                return next_loc

            next_loc_dirs = TRACE_CONNECTIONS[self[next_loc]].copy()
            next_loc_dirs.remove(REVERSE_DIRECTION[next_dir])
            next_dir = next_loc_dirs[0]

    def early_loop_close(self, loc: Loc, candidate: str) -> bool:
        # check if the given candidate trace for the location would create an early closing of the loop
        starting_directions = TRACE_CONNECTIONS[candidate]
        traced_locs = [
            self.trace_connections(loc, direction) for direction in starting_directions
        ]
        # if both ends of the trace point to the same location, it will close the loop
        # which is only a problem if the entire loop isn't finished yet!
        return len(set(traced_locs)) == 1 and self.damaged_trace_count > 2

    def filling_pass(self, with_early_loop_close_check: bool = False) -> int:
        # returns number of changes
        changes = 0
        for loc, value in self.items():
            if value != ".":
                continue

            possible_chars = self.possible_traces(loc)
            if with_early_loop_close_check:
                possible_chars = {
                    pc for pc in possible_chars if not self.early_loop_close(loc, pc)
                }

            if len(possible_chars) == 1:
                changes += 1
                self[loc] = next(iter(possible_chars))

        return changes

    @property
    def printing_time(self) -> int:
        return sum(
            [
                TRACE_PRINT_TIME.get(v, 0) * (1 + k[1] + k[0] * 1000)
                for k, v in self.items()
            ]
        )

    @property
    def damaged_trace_count(self) -> int:
        return sum(1 for v in self.values() if v == ".")

    def to_console(self):
        xsize = max([loc[0] for loc in self]) + 1
        ysize = max([loc[1] for loc in self]) + 1
        for y in range(ysize):
            print("".join(self[x, y] for x in range(xsize)))


def part1(lines: list[str]) -> int:
    board = Mainboard.from_lines(lines)

    while board.filling_pass() > 0:
        pass

    return board.printing_time


def part2(lines: list[str]) -> int:
    board = Mainboard.from_lines(lines)

    while board.filling_pass(with_early_loop_close_check=True) > 0:
        pass

    assert "." not in board.values()

    return board.printing_time


if __name__ == "__main__":
    lines = read_input(Path(__file__).resolve().parent / "input.txt")
    print("Part 1 answer:", part1(lines))
    print("Part 2 answer:", part2(lines))
