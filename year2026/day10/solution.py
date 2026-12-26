import math
from heapq import heappop, heappush
from pathlib import Path

from year2026.directions import StraightDirection as Dir
from year2026.directions import translate_position
from year2026.grid import Grid2D
from year2026.grid import Position as Loc
from year2026.utils import generate_sections, read_input


class TimeMaze(Grid2D):
    def __init__(self, grid: Grid2D) -> None:
        super().__init__(grid)
        self.distance_to_target: dict[Loc, int] = {}
        self.map_distances_from_targets()

    def map_distances_from_targets(self, target_char: str = "S"):
        targets = self.get_positions(target_char)
        for target in targets:
            self.distance_to_target[target] = 0
            heap = []
            heappush(heap, (0, target))
            while heap:
                dist, loc = heappop(heap)
                for d in Dir:
                    new_loc = translate_position(loc, d)
                    if new_loc not in self.distance_to_target and self[new_loc] != "#":
                        self.distance_to_target[new_loc] = dist + 1
                        heappush(heap, (dist + 1, new_loc))

    def fewest_moves_solo(self, start: Loc) -> int:
        return self.distance_to_target[start]

    def fewest_moves_group(self, starts: list[Loc], target_char: str = "S") -> int:
        # Move all robots in the region at the same time.
        # IDEA: do not track visited nodes. Instead, use heuristic for distance from target,
        # which can be preprocessed for every node in the graph. It's basically A* search.
        # What to track in the heap? The cost is number of commands so far plus the combined distances from target.
        # You also want to track number of commands separately as that is the end result.
        # And the locations of all robots of course.

        heap = []
        state = tuple(starts)
        heuristic = max(self.distance_to_target[loc] for loc in starts)
        heappush(heap, (heuristic, 0, state))  # cost, command count, locations
        lowest_counts = {state: 0}  # tracking joint state costs

        while heap:
            _, command_count, state = heappop(heap)
            if state in lowest_counts and command_count > lowest_counts[state]:
                continue

            if all(self[loc] == target_char for loc in state):
                return command_count

            for d in Dir:
                new_locs = []
                for loc in state:
                    new_loc = translate_position(loc, d)
                    new_locs.append(new_loc if self[new_loc] != "#" else loc)

                new_state = tuple(new_locs)
                new_command_count = command_count + 1

                if new_command_count < lowest_counts.get(new_state, math.inf):
                    heuristic = max(self.distance_to_target[loc] for loc in new_locs)
                    heappush(
                        heap,
                        (new_command_count + heuristic, new_command_count, new_state),
                    )
                    lowest_counts[new_state] = new_command_count

        raise ValueError("Target not found")


def part1(lines: list[str]) -> int:
    sum_per_region = []
    for region in generate_sections(lines):
        grid = TimeMaze.from_lines(region)
        robots = grid.get_positions("@")
        sum_per_region.append(sum(grid.fewest_moves_solo(robot) for robot in robots))

    return math.prod(sum_per_region)


def part2_per_region(lines: list[str]) -> int:
    grid = TimeMaze.from_lines(lines)
    robots = grid.get_positions("@")
    return grid.fewest_moves_group(robots)


def part2(lines: list[str]) -> int:
    sum_per_region = [part2_per_region(region) for region in generate_sections(lines)]
    return math.prod(sum_per_region)


if __name__ == "__main__":
    lines = read_input(Path(__file__).with_name("input.txt"))
    print("Part 1 answer:", part1(lines))
    print("Part 2 answer:", part2(lines))
