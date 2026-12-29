from heapq import heappop, heappush
from itertools import combinations
from pathlib import Path

import networkx as nx

from year2026.directions import (
    REVERSE_DIRECTION,
    translate_position,
)
from year2026.directions import StraightDirection as Dir
from year2026.grid import Grid2D

type Rooms = dict[str, Grid2D]
type Paths = dict[frozenset[Dir], int | None]
type Loc = tuple[int, int]


def parse_input(the_input: str) -> tuple[Rooms, Rooms]:
    recursive_rooms: Rooms = {}
    mundane_rooms: Rooms = {}

    for section in the_input.split("\n\n\n"):
        room, recurse, mundane = section.split("\n\n")
        room_letter = room.split('"')[1]
        recursive_rooms[room_letter] = Grid2D.from_lines(recurse.splitlines())
        mundane_rooms[room_letter] = Grid2D.from_lines(mundane.splitlines())

    return recursive_rooms, mundane_rooms


def get_side_locs(max_idx: int) -> dict[Dir, Loc]:
    return {
        Dir.LEFT: (0, max_idx // 2),
        Dir.RIGHT: (max_idx, max_idx // 2),
        Dir.UP: (max_idx // 2, 0),
        Dir.DOWN: (max_idx // 2, max_idx),
    }


def collapse_mundane_room(room: Grid2D) -> Paths:
    max_idx = max(x for x, y in room)  # size - 1
    side_locs = get_side_locs(max_idx)
    graph = room.build_graph()
    paths = {}
    for p1, p2 in combinations(side_locs, 2):
        loc1, loc2 = side_locs[p1], side_locs[p2]
        paths[frozenset([p1, p2])] = (
            nx.shortest_path_length(graph, loc1, loc2) + 1
            if nx.has_path(graph, loc1, loc2)
            else None
        )

    # note that 'paths' counts number of nodes, not steps
    # also note there are some rooms that have no connections at all!
    return paths


def collapse_recursive_room(room: Grid2D, previous_paths: dict[str, Paths]) -> Paths:
    max_idx = max(x for x, y in room)  # size - 1
    side_locs = get_side_locs(max_idx)
    paths = {}

    for p1, p2 in combinations(side_locs, 2):
        loc1, loc2 = side_locs[p1], side_locs[p2]

        # Find the cheapest route through the rooms represented by this grid.
        heap = []
        best_counts = {(loc1, p1): 0}
        best_count = None
        heappush(heap, (0, loc1, p1))
        while heap:
            node_count, loc, from_direction = heappop(heap)
            if node_count != best_counts[(loc, from_direction)]:
                continue

            current_letter = room[loc]
            current_paths = previous_paths[current_letter]
            if loc == loc2:
                end_count = current_paths.get(frozenset([from_direction, p2]))
                if end_count is not None:
                    total_count = node_count + end_count
                    if best_count is None or total_count < best_count:
                        best_count = total_count

            possible_paths = [
                p
                for p in current_paths
                if from_direction in p and current_paths[p] is not None
            ]
            for p in possible_paths:
                new_dir = next(x for x in p if x != from_direction)
                new_loc = translate_position(loc, new_dir)
                if new_loc not in room:
                    continue

                added_node_count = current_paths[p]
                new_state = (new_loc, REVERSE_DIRECTION[new_dir])
                new_count = node_count + added_node_count
                if new_count < best_counts.get(new_state, float("inf")):
                    best_counts[new_state] = new_count
                    heappush(heap, (new_count, *new_state))

        paths[frozenset([p1, p2])] = best_count

    return paths


def part1(the_input: str) -> int:
    """
    Approach:

    First collapse the mundane rooms to the number of nodes between each set of two
    cardinal directions (or None if there is no path). I can use the existing Grid2D
    to networkx graph implementation for this.

    Then do the same for the first level of recursion. It's more difficult now to make
    graphs so I could do some Dijkstra's. But the goal is again to collapse each
    recursive room to number of nodes between each set of two directions.

    Repeat that until we have enough recursive deployments to get room T from left to right.
    I know from Reddit that the paths always start from the exact middle of the side.
    """
    recursive_rooms, mundane_rooms = parse_input(the_input)
    collapsed_mundane = {r: collapse_mundane_room(g) for r, g in mundane_rooms.items()}
    previous_paths = collapsed_mundane.copy()

    for _ in range(8):
        previous_paths = {
            r: collapse_recursive_room(g, previous_paths)
            for r, g in recursive_rooms.items()
        }

    return (
        collapse_recursive_room(recursive_rooms["T"], previous_paths)[
            frozenset([Dir.LEFT, Dir.RIGHT])
        ]
        - 1
    )


if __name__ == "__main__":
    with open(Path(__file__).with_name("input.txt")) as f:
        the_input = f.read()

    print("Part 1 answer:", part1(the_input))
