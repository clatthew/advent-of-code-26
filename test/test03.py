from pytest import fixture, mark
from src.day01 import get_input
from src.day03 import (
    part_1,
    squares_from_corner,
    squares_from_corner_2,
    complete_square,
    part_2,
)


@fixture
def puzzle_input():
    return get_input("input/day03.txt")


class Testsquares_from_corner:
    @mark.it("3x3 case with one square")
    def test_1(self):
        input = ["#.#", "...", "#.#"]
        expected = 1
        result = squares_from_corner(input)
        assert result == expected

    @mark.it("3x3 case with no square")
    def test_2(self):
        input = ["#.#", "...", "..#"]
        expected = 0
        result = squares_from_corner(input)
        assert result == expected


class Testpart_1:
    @mark.it("Corrent answer for 1-square test input")
    def test_1(self):
        input = ["#.###", ".##.#", "##.##", ".#.#.", ".##.#"]  # 1
        expected = 1
        result = part_1(input)
        assert result == expected

    @mark.it("Corrent answer for 7x7 2-square test input")
    def test_2(self):
        input = [
            "#...#..",
            ".......",
            "..#...#",
            ".......",
            "#...#..",
            ".......",
            "..#...#",
        ]  # 2
        expected = 2
        result = part_1(input)
        assert result == expected

    @mark.it("Corrent answer for 5x5 2-square test input")
    def test_3(self):
        input = [".##..", ".##.#", ".....", "#.##.", "..##."]  # 3
        expected = 2
        result = part_1(input)
        assert result == expected

    @mark.it("Corrent answer for 5-square test input")
    def test_4(self):
        input = ["#.#.#", ".....", "#.#.#", ".....", "#.#.#"]  # 5
        expected = 5
        result = part_1(input)
        assert result == expected

    @mark.it("Corrent answer for 30-square test input")
    def test_5(self):
        input = ["#####", "#####", "#####", "#####", "#####"]  # 30
        expected = 30
        result = part_1(input)
        assert result == expected

    @mark.it("Corrent answer for puzzle input")
    def test_6(self, puzzle_input):
        expected = 325
        result = part_1(puzzle_input)
        assert result == expected


class Testsquares_from_corner_2:
    @mark.it("Single square in 5x5 1/16 rotation")
    def test_1(self):
        grid = [
            ".#...",
            "....#",
            ".....",
            "#....",
            "...#.",
        ]
        expected = 1
        result = squares_from_corner_2([0, 1], grid)
        assert result == expected

    @mark.it("Single square in 5x5 1/8 rotation")
    def test_2(self):
        grid = ["..#..", ".....", "#...#", ".....", "..#.."]
        expected = 1
        result = squares_from_corner_2([0, 2], grid)
        assert result == expected

    @mark.it("Another single square rotation")
    def test_3(self):
        grid = [
            "....#..",
            ".......",
            "#......",
            ".......",
            "......#",
            ".......",
            "..#....",
        ]
        expected = 1
        result = squares_from_corner_2([0, 4], grid)
        assert result == expected


class Testcomplete_square:
    @mark.it("top 2 points of 5x5 1/8 rotation")
    def test_1(self):
        A = [0, 2]
        B = [2, 4]
        C, D = complete_square(A, B)
        assert C == [4, 2]
        assert D == [2, 0]


class Testpart_2:
    @mark.it("test data 1")
    def test_1(self):
        input = [
            "..#....",
            "....#..",
            ".#....#",
            "...#...",
            "#....#.",
            "..#....",
            "....#..",
        ]  # 6
        expected = 6
        result = part_2(input)
        assert result == expected

    @mark.it("test data 2")
    def test_2(self):
        input = [
            "#.###",
            ".##.#",
            "##.##",
            ".#.#.",
            ".##.#",
        ]  # 5
        expected = 5
        result = part_2(input)
        assert result == expected

    @mark.skip
    @mark.it("test data 3")
    def test_3(self):
        input = [
            "#######",
            "#######",
            "#######",
            "#######",
            "#######",
            "#######",
            "#######",
        ]  # 196
        expected = 196
        result = part_2(input)
        assert result == expected

    @mark.skip
    @mark.it("puzzle input")
    def test_4(self, puzzle_input):
        expected = 1252
        result = part_2(puzzle_input)
        assert result == expected
