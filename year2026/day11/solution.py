from pathlib import Path

from year2026.utils import read_input

type Range = tuple[int, int]  # ends inclusive


def part1(lines: list[str]) -> int:
    acc = 2026
    for line in lines:
        if "if" in line:
            condition = line.split(" if acc ")[1]
            operator, number = condition.split(" ")
            if operator == ">" and acc <= int(number):
                continue
            if operator == "<" and acc >= int(number):
                continue

        operation = line.removeprefix("acc = ").split(" if ")[0]
        if " + " in operation:
            acc += int(operation.removeprefix("acc + "))
        if " - " in operation:
            acc = int(operation.removesuffix(" - acc")) - acc

    return acc


def validate_condition(range: Range, operator: str, reference: int) -> Range | None:
    a, b = range
    if operator == ">":
        if b <= reference:
            return None
        elif a > reference:
            return range
        else:
            return reference + 1, b
    elif operator == "<":
        if a >= reference:
            return None
        elif b < reference:
            return range
        else:
            return a, reference - 1

    raise ValueError("Unknown operator")


def invalidate_condition(range: Range, operator: str, reference: int) -> Range | None:
    a, b = range
    if operator == ">":
        if a > reference:
            return None
        elif b <= reference:
            return range
        else:
            return a, reference
    elif operator == "<":
        if b < reference:
            return None
        elif a >= reference:
            return range
        else:
            return reference, b

    raise ValueError("Unknown operator")


def coalesce_ranges(ranges: list[Range]) -> list[Range]:
    ranges.sort(key=lambda x: x[0])

    for range in ranges:
        assert range[0] <= range[1]

    result = [ranges[0]]
    for range in ranges[1:]:
        previous_range = result[-1]
        if range[0] > previous_range[1] + 1:
            result.append(range)
            continue

        result[-1] = previous_range[0], max(previous_range[1], range[1])

    return result


def invert_line(ranges_after: list[Range], line: str) -> list[Range]:
    # perform addition or subtraction first, regardless of condition presence
    operation = line.removeprefix("acc = ").split(" if ")[0]
    if " + " in operation:
        number = int(operation.removeprefix("acc + "))
        ranges_before = [(x - number, y - number) for x, y in ranges_after]
    elif " - " in operation:
        number = int(operation.removesuffix(" - acc"))
        # note x and y swap places here!
        ranges_before = [(number - y, number - x) for x, y in ranges_after]
    else:
        raise ValueError("Unknown operation")

    if " if " not in line:
        # easy part, no conditions so just ranges shifting.
        return ranges_before

    # now the tough part, evaluating the condition
    # the ranges_before are only valid if the condition is true.
    # the ranges_after are only valid if the condition is false.
    # the set of these valid ranges is the result.

    operator, reference = line.split("if acc ")[1].split(" ")
    assert operator in [">", "<"]
    reference = int(reference)

    valid_ranges_before = [
        x
        for range in ranges_before
        if (x := validate_condition(range, operator, reference)) is not None
    ]
    valid_ranges_after = [
        x
        for range in ranges_after
        if (x := invalidate_condition(range, operator, reference)) is not None
    ]

    return coalesce_ranges(valid_ranges_before + valid_ranges_after)


def part2(lines: list[str]) -> int:
    ranges: list[Range] = [(2026, 2026)]
    for i, line in enumerate(reversed(lines)):
        ranges = invert_line(ranges, line)
        print(f"Range count after step {i + 1}/{len(lines)}: {len(ranges)}")

    return sum(y - x + 1 for x, y in ranges)


if __name__ == "__main__":
    lines = read_input(Path(__file__).with_name("input.txt"))
    print("Part 1 answer:", part1(lines))
    print("Part 2 answer:", part2(lines))
