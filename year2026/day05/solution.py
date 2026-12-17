from collections import deque
from functools import cache
from pathlib import Path

from year2026.utils import read_input


@cache
def push_button(display: int, button: str) -> int:
    button = button.lstrip("[").rstrip("]")

    # multiply
    if button.startswith("*"):
        number = int(button[1:])
        return display * number

    # divide
    if button.startswith("/"):
        number = int(button[1:])
        return display // number

    # replace
    if "->" in button:
        left, right = button.split("->")
        return int(str(display).replace(left, right))

    # oct
    if button == "oct":
        if display == 0:
            return 0
        return int(oct(display).lstrip("0o"))

    # backspace
    if button == "bksp":
        if len(str(display)) == 1:
            return 0
        return int(str(display)[:-1])

    # append
    if display == 0:
        return int(button)
    else:
        return int(str(display) + button)


def part1(lines: list[str]) -> int:
    buttons = lines[0].split(" ")
    possible_numbers = {0}
    for _ in range(3):
        new_possible_numbers = set()
        for num in possible_numbers:
            for button in buttons:
                new_possible_numbers.add(push_button(num, button))
        possible_numbers = new_possible_numbers

    return sum(possible_numbers)


def part2(lines: list[str]) -> int:
    buttons = lines[0].split(" ")
    display_values = {0}
    queue = deque()

    for btn in buttons:
        queue.append((0, btn))

    while len(queue) > 0:
        value, button = queue.popleft()
        new_val = push_button(value, button)
        if new_val in display_values or len(str(new_val)) > 4:
            continue

        display_values.add(new_val)
        for btn in buttons:
            queue.append((new_val, btn))

    return sum(display_values)


if __name__ == "__main__":
    lines = read_input(Path(__file__).with_name("input.txt"))
    print("Part 1 answer:", part1(lines))
    print("Part 2 answer:", part2(lines))
