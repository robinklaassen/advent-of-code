from pathlib import Path

from year2026.day12.solution import (
    collapse_mundane_room,
    collapse_recursive_room,
    parse_input,
    part1,
)
from year2026.directions import StraightDirection as Dir


def test_part1():
    with open(Path(__file__).with_name("sample.txt")) as f:
        the_input = f.read()

    assert part1(the_input) == 19472200


def test_recursive_collapse_finds_sample_route():
    recursive_rooms, mundane_rooms = parse_input(
        (Path(__file__).parent / "sample.txt").read_text()
    )
    mundane_paths = {
        name: collapse_mundane_room(room) for name, room in mundane_rooms.items()
    }

    paths = collapse_recursive_room(recursive_rooms["T"], mundane_paths)

    assert paths[frozenset([Dir.LEFT, Dir.RIGHT])] == 41
