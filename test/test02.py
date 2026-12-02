from pytest import fixture, mark
from src.day02 import part_1, part_2, step_dist


@fixture
def puzzle_input():
    with open("input/day02.txt", "r") as f:
        return f.read()


class Teststep_dist:
    @mark.it("red to red")
    def test_1(self):
        input = ("r", "r")
        expected = 6
        result = step_dist(*input)
        assert result == expected


class Testpart_1:
    @mark.it("with test input 1")
    def test_1(self):
        input = "vbgyor"
        expected = 30
        result = part_1(input)
        assert result == expected

    @mark.it("with test input 2")
    def test_2(self):
        input = "roygbv"
        expected = 11
        result = part_1(input)
        assert result == expected

    @mark.it("with test input 3")
    def test_3(self):
        input = "vvvvvv"
        expected = 35
        result = part_1(input)
        assert result == expected

    @mark.it("with puzzle input")
    def test_4(self, puzzle_input):
        expected = 3914
        result = part_1(puzzle_input)
        assert result == expected


class Testpart_2:
    @mark.it("with test input 1")
    def test_1(self):
        input = "vrvbvg"
        expected = 33
        result = part_2(input)
        assert result == expected

    @mark.it("with test input 2")
    def test_2(self):
        input = "groovyyoyo"
        expected = 55
        result = part_2(input)
        assert result == expected

    @mark.it("with test input 3")
    def test_3(self):
        input = "roygbvroygbvroygbv"
        expected = 103
        result = part_2(input)
        assert result == expected

    @mark.it("with puzzle input")
    def test_4(self, puzzle_input):
        expected = 6451
        result = part_2(puzzle_input)
        assert result == expected
