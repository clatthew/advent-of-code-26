from pytest import fixture, mark
from src.day08 import add_to_password, part_1, part_2


@fixture
def puzzle_input():
    with open("input/day08.txt", "r") as f:
        content = [line.strip("\n") for line in f]
    content_l = [i.split(": ") for i in content]
    keys = [i[0] for i in content_l]
    vals = [i[1] for i in content_l]
    return dict(zip(keys, vals))


@fixture
def test_input():
    return {"Seed": "abcde", "Password start": 60, "Password length": 8}


@fixture
def part_2_offset():
    return 100_000_000_000_000


class Testadd_to_password:
    @mark.it("n=1")
    def test_1(self):
        password = "abcde"
        n = 1
        expected = "abcdea"
        result = add_to_password(password, n)
        assert result == expected

    @mark.it("n=3")
    def test_2(self):
        password = "abcdeacb"
        n = 3
        expected = "abcdeacbedc"
        result = add_to_password(password, n)
        assert result == expected


class Testpart_1:
    @mark.it("Correct password for test input")
    def test_1(self, test_input):
        expected = "dceacbed"
        result = part_1(
            test_input["Seed"],
            test_input["Password start"],
            test_input["Password length"],
        )
        assert result == expected

    @mark.it("Correct password for puzzle input")
    def test_2(self, puzzle_input):
        expected = "shjgrcqwhjqcshqc"
        result = part_1(
            puzzle_input["Seed"],
            int(puzzle_input["Password start"]),
            int(puzzle_input["Password length"]),
        )
        assert result == expected


class Testpart_2:
    @mark.it("Correct password for test input, without offset")
    def test_1(self, test_input):
        expected = "dceacbed"
        result = part_2(
            test_input["Seed"],
            test_input["Password start"],
            test_input["Password length"],
        )
        assert result == expected

    @mark.it("Correct password for puzzle input, without offset")
    def test_2(self, puzzle_input):
        expected = "dceacbed"
        result = part_2(
            puzzle_input["Seed"],
            puzzle_input["Password start"],
            puzzle_input["Password length"],
        )
        assert result == expected

    @mark.it("Correct password for test input, with offset")
    def test_3(self, test_input, part_2_offset):
        expected = "edebcaac"
        result = part_2(
            test_input["Seed"],
            test_input["Password start"],
            test_input["Password length"],
            part_2_offset,
        )
        assert result == expected

    @mark.it("Correct password for puzzle input, with offset")
    def test_4(self, puzzle_input, part_2_offset):
        expected = ""
        result = part_2(
            puzzle_input["Seed"],
            puzzle_input["Password start"],
            puzzle_input["Password length"],
            part_2_offset,
        )
        assert result == expected
