from functools import cache
from pathlib import Path

import networkx as nx
import z3
from ipysigma import Sigma

from year2026.utils import read_input


def make_graph(lines: list[str]):
    graph = nx.Graph()
    for line in lines:
        if "from" in line:
            src = line.split(" ")[0]
            tgt = line.split(" ")[-1]
            graph.add_edge(src, tgt)

        if "between" in line:
            src, rest = line.split(" is between ")
            left, right = rest.split(" and ")
            graph.add_edge(src, left)
            graph.add_edge(src, right)

    Sigma(graph, height=1000).to_html("graph.html")


def solve_recursively(lines: list[str], target: str) -> str:
    locs = {k: v for (k, v) in [line.split(" is ") for line in lines]}

    @cache
    def find(name: str) -> tuple[int, int]:
        spec = locs[name]
        if spec.startswith("at"):
            left, right = spec[3:].split(",")
            return int(left), int(right)

        if spec.startswith("between"):
            left, right = spec.removeprefix("between ").split(" and ")
            locleft = find(left)
            locright = find(right)
            return int((locleft[0] + locright[0]) / 2), int(
                (locleft[1] + locright[1]) / 2
            )

        if spec[0] in ["+", "-"]:
            diff, source = spec.split(" from ")
            dx, dy = diff.split(",")
            locsource = find(source)
            return locsource[0] + int(dx), locsource[1] + int(dy)

        raise NotImplementedError

    return ",".join([str(c) for c in find(target)])


def part1(lines: list[str]) -> str:
    return solve_recursively(lines, "SHOVEL")


def part2(lines: list[str]) -> str:
    # Solve using the Z3 solver since recursion does not work here

    # NOTE don't use the dictionary form! There are duplicate loc definitions!!
    # locs = {k: v for (k, v) in [line.split(" is ") for line in lines]}

    variables: dict[str, list[z3.ArithRef]] = {}

    def get_var(name: str) -> list[z3.ArithRef]:
        if name not in variables:
            result = z3.RealVector(name, 2)  # reals, not ints; some locs are half-ints
            variables[name] = result

        return variables[name]

    solver = z3.Solver()

    for line in lines:
        loc, spec = line.split(" is ")
        locvar = get_var(loc)

        if spec.startswith("at"):
            x, y = spec[3:].split(",")
            solver.assert_and_track(locvar[0] == int(x), line + " - X")
            solver.assert_and_track(locvar[1] == int(y), line + " - Y")

        if spec[0] in ["+", "-"]:
            diffs, target = spec.split(" from ")
            targetvar = get_var(target)
            dx, dy = diffs.split(",")
            solver.assert_and_track(locvar[0] == targetvar[0] + int(dx), line + " - X")
            solver.assert_and_track(locvar[1] == targetvar[1] + int(dy), line + " - Y")

        if spec.startswith("between"):
            left, right = spec.removeprefix("between ").split(" and ")
            leftvar = get_var(left)
            rightvar = get_var(right)
            solver.assert_and_track(
                locvar[0] * 2 == leftvar[0] + rightvar[0], line + " - X"
            )
            solver.assert_and_track(
                locvar[1] * 2 == rightvar[1] + leftvar[1], line + " - Y"
            )

    xvar = get_var("X")

    if solver.check() == z3.unsat:
        core = solver.unsat_core()
        print(core)
        return "ERROR - RESULT UNSATISFIABLE"

    model = solver.model()

    return ",".join(str(model[x]) for x in xvar)


if __name__ == "__main__":
    lines = read_input(Path(__file__).with_name("input.txt"))
    make_graph(lines)
    print("Part 1 answer:", part1(lines))
    print("Part 2 answer:", part2(lines))
