from collections import UserDict
from operator import itemgetter
from typing import Self

import networkx as nx

from year2026.directions import Direction, StraightDirection, translate_position

type Position = tuple[int, int]


class Grid2D(UserDict[tuple[int, int], str]):
    """An Advent of Code favorite. Indexed by (x, y) from top left."""

    @classmethod
    def empty(cls, xsize: int, ysize: int) -> Grid2D:
        return cls({(i, j): "." for i in range(xsize) for j in range(ysize)})

    @classmethod
    def from_lines(cls, lines: list[str]) -> Self:
        return cls(
            {
                (i, j): lines[j][i]
                for i in range(len(lines[0]))
                for j in range(len(lines))
            }
        )

    @property
    def size(self) -> tuple[int, int]:
        return (
            max(self.keys(), key=itemgetter(0))[0] + 1,
            max(self.keys(), key=itemgetter(1))[1] + 1,
        )

    @property
    def unique_chars(self) -> set[str]:
        return set(self.values())

    def get_positions(self, char: str) -> list[Position]:
        return [p for p, c in self.items() if c == char]

    def print(self):
        xsize, ysize = self.size
        for y in range(ysize):
            print("".join(self[x, y] for x in range(xsize)))

    def build_graph(self) -> nx.Graph:
        graph = nx.Graph()
        for pos, char in self.items():
            if char == "#":
                continue

            graph.add_node(pos)
            for direction in StraightDirection:
                neighbor = translate_position(pos, direction)
                neighbor_char = self.get(neighbor, None)
                if neighbor_char != "#":
                    graph.add_edge(pos, neighbor)
        return graph

    def concat_in_direction(
        self, x_start: int, y_start: int, length: int, direction: Direction
    ) -> str:
        output = ""
        for s in range(length):
            x = x_start + s * direction.value[0]
            y = y_start + s * direction.value[1]
            if (x, y) not in self:
                break

            output += self[x, y]

        return output
