from pytest import fixture, mark
from src.day01 import get_input
from src.day07 import (
    part_1,
    apply_is_between,
    apply_from,
    apply_is_at,
    find_from_synonyms,
    remove_synonyms,
    find_between_synonyms,
    from_between,
)


@fixture
def puzzle_input():
    return get_input("input/day07.txt")


class Testapply__is_between:
    @mark.it("First item missing")
    def test_2(self):
        instruction = ["A", "is", "between", "F", "and", "C"]
        known_locations = {"C": (0, 0), "F": (4, 2)}
        expected = {"A": (2, 1), "F": (4, 2), "C": (0, 0)}
        result = apply_is_between(instruction, known_locations)
        assert result == expected

    @mark.it("Second item missing")
    def test_3(self):
        instruction = ["A", "is", "between", "F", "and", "C"]
        known_locations = {"A": (2, 1), "C": (0, 0)}
        expected = {"A": (2, 1), "F": (4, 2), "C": (0, 0)}
        result = apply_is_between(instruction, known_locations)
        assert result == expected

    @mark.it("Third item missing")
    def test_1(self):
        instruction = ["A", "is", "between", "F", "and", "C"]
        known_locations = {"A": (2, 1), "F": (4, 2)}
        expected = {"A": (2, 1), "F": (4, 2), "C": (0, 0)}
        result = apply_is_between(instruction, known_locations)
        assert result == expected


class Testapply_from:
    @mark.it("First item missing")
    def test_1(self):
        instruction = ["C", "is", "-91,+60", "from", "D"]
        known_locations = {"D": (1, 1)}
        expected = {"C": (-90, 61), "D": (1, 1)}
        result = apply_from(instruction, known_locations)
        assert result == expected

    @mark.it("Second item missing")
    def test_2(self):
        instruction = ["C", "is", "-91,+60", "from", "D"]
        known_locations = {"C": (-90, 61)}
        expected = {"C": (-90, 61), "D": (1, 1)}
        result = apply_from(instruction, known_locations)
        assert result == expected


class Testapply_is_at:
    @mark.it("Adds item to known locations")
    def test_1(self):
        instruction = ["C", "is", "at", "10606,13707"]
        known_locations = {"A": (-5, -5)}
        expected = {"A": (-5, -5), "C": (10606, 13707)}
        result = apply_is_at(instruction, known_locations)
        assert result == expected


class Testfind_synonyms:
    @mark.it("Single same-direction synonym")
    def test_1(self):
        instructions = [
            "C is -91,+60 from D",
            "E is -91,+60 from D",
            "B is +17,-161 from A",
        ]
        expected = {"C": ["E"]}
        result = find_from_synonyms(instructions)
        assert result == expected

    @mark.it("Both-direction synonym")
    def test_2(self):
        instructions = [
            "C is -91,+60 from D",
            "E is +91,-60 from C",
            "B is +17,-161 from A",
            "J is -91,+60 from D",
        ]
        expected = {"C": ["J"], "E": ["D"]}
        result = find_from_synonyms(instructions)
        assert result == expected


class Testremove_synonyms:
    def test_1(self):
        instructions = [
            "C is -91,+60 from D",
            "E is +91,-60 from C",
            "B is +17,-161 from A",
            "J is -91,+60 from D",
        ]
        expected = [
            "C is -91,+60 from E",
            "E is +91,-60 from C",
            "B is +17,-161 from A",
        ]
        synonyms = {"C": ["J"], "E": ["D"]}
        result = remove_synonyms(instructions, synonyms)
        assert result == expected


class Testpart_1:
    # @mark.skip
    def test_test_input(self):
        instructions = [
            "A is at 10606,13707",
            "B is +17,-161 from A",
            "C is -91,+60 from D",
            "E is at 10379,13888",
            "G is +0,-0 from H",
            "SHOVEL is between F and C",
            "F is at 9960,13817",
            "D is between E and B",
        ]
        expected = (10185, 13797)
        result = part_1(instructions)
        assert result == expected

    # @mark.skip
    def test_puzzle_input(self, puzzle_input):
        expected = (10599, 11485)
        result = part_1(puzzle_input)
        assert result == expected


class Testpart_2:
    @mark.skip
    def test_puzzle_input(self, puzzle_input):
        expected = ()
        target = "X"
        result = part_1(puzzle_input, target)
        assert result == expected

    # @mark.skip
    @mark.it("Find VJVF")
    def test_1(self, puzzle_input):
        expected = ()
        target = "VJVF"
        result = part_1(puzzle_input, target)
        assert result == expected

    # @mark.skip
    @mark.it("Find TW")
    def test_2(self, puzzle_input):
        expected = ()
        target = "TW"
        result = part_1(puzzle_input, target)
        assert result == expected


class Testfind_between_synonyms:
    def test_1(self):
        instructions = ["NHHJ is between GSN and NVP", "PPMM is between NVP and GSN"]
        expected = {"NHHJ": ["PPMM"]}
        result = find_between_synonyms(instructions)
        assert result == expected


class Testfrom_between:
    def test_1(self):
        information = ["H is between A and B", "H is +1,+1 from B"]
        expected = ["B,H"]
        result = from_between(information)
        assert result == expected

    def test_2(self):
        information = ["H is between A and B", "A is +2,+2 from B"]
        expected = ["A,B"]
        result = from_between(information)
        assert result == expected
