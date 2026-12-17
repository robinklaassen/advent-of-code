from pathlib import Path

from ipysigma import Sigma
from networkx import Graph

from year2026.utils import read_input


def build_graph(lines: list[str]) -> Graph:
    graph = Graph()
    for line in lines:
        left, right = line.split("-")
        for target in right.split(","):
            graph.add_edge(left, target)

    return graph


def part1(lines: list[str]):
    graph = build_graph(lines)

    Sigma(graph, height=1200).to_html("sigma.html")
    # wait for layout to become square-ish
    # take square root of node count to get side length
    # then count from a corner

    # there is probably an algorithm as well
    # determine the 4 corners: only nodes with degree 2
    # for each corner, count steps to all other nodes
    # the center node is the same amount of steps from every corner
    # works with 3 corners instead of 4 if you want speed


def part2(lines: list[str]) -> int: ...


if __name__ == "__main__":
    lines = read_input(Path(__file__).with_name("input.txt"))
    part1(lines)
    print("Part 2 answer:", part2(lines))
