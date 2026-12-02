from pytest import fixture, mark
from src.day01 import (
    get_input,
    part_1,
    part_2,
    ids_to_int,
)


@fixture
def puzzle_input():
    return get_input("input/day01.txt")


class Testget_input:
    @mark.it("returns a list")
    def test_1(self, puzzle_input):
        assert isinstance(puzzle_input, list)

    @mark.it("returns an object with correct first element")
    def test_2(self, puzzle_input):
        assert puzzle_input[0] == "404"

    @mark.it("returns an object with correct number of elements")
    def test_3(self, puzzle_input):
        assert len(puzzle_input) == 1997


class Testids_to_int:
    @mark.it("Converts list of int-strings to ints")
    def test_1(self):
        input = ["1", "4", "5"]
        expected = [1, 4, 5]
        result = ids_to_int(input)
        assert result == expected


class Testpart_1:
    @mark.it("with sample input")
    def test_1(self):
        input = [1, 3, 6, 7, 4, 6, 3, 3, 5, 4]
        expected = 72
        result = part_1(input)
        assert result == expected

    @mark.it("with puzzle input")
    def test_2(self, puzzle_input):
        expected = 687028804
        result = part_1(ids_to_int(puzzle_input))
        assert result == expected


class Testpart_2:
    @mark.it("with sample input")
    def test_1(self):
        input = [1, 1, 1, 2, 3, 3, 3, 4, 4, 5, 5, 5, 6, 6]
        expected = 48
        result = part_2(input)
        assert result == expected

    @mark.it("with puzzle input")
    def test_2(self, puzzle_input):
        expected = 687028804
        result = part_2(ids_to_int(puzzle_input))
        assert result == expected
