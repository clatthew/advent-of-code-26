from pytest import fixture, mark
from src.day01 import get_input
from src.day04 import find_barcode_period, try_period, part_1, part_2


@fixture
def puzzle_input():
    return get_input("input/day04.txt")


class Testtry_period:
    @mark.it("barcode length 3 alredy in most efficient form has period 3")
    def test_10(self):
        barcode = "gbr"
        period = 3
        result = try_period(barcode, period)
        assert result

    @mark.it("barcode length 3 alredy in most efficient form doesn't have period 2")
    def test_101(self):
        barcode = "gbr"
        period = 2
        result = try_period(barcode, period)
        assert not result

    @mark.it("test data 1")
    def test_1(self):
        barcode = "o??v???y"
        period = 5
        result = try_period(barcode, period)
        assert result

    @mark.it("test data 4")
    def test_7(self):
        barcode = "rgbrgbrgbr"
        period = 3
        result = try_period(barcode, period)
        assert result

    @mark.it("returns false for period 1 for a barcode with period 3")
    def test_71(self):
        barcode = "rgbrgbrgbr"
        period = 1
        result = try_period(barcode, period)
        assert not result

    @mark.it("three question marks has period 1")
    def test_51(self):
        barcode = "???"
        period = 1
        result = try_period(barcode, period)
        assert result

    @mark.it("three question marks has period 2")
    def test_52(self):
        barcode = "???"
        period = 2
        result = try_period(barcode, period)
        assert result


class Testfind_barcode_period:
    @mark.it("all question marks")
    def test_5(self):
        input = "???"
        expected = 1
        result = find_barcode_period(input)
        assert result == expected

    @mark.it("question marks with single letter")
    def test_4(self):
        input = "??b?????"
        expected = 1
        result = find_barcode_period(input)
        assert result == expected

    @mark.it("barcode length 1 alredy in most efficient form")
    def test_9(self):
        input = "g"
        expected = 1
        result = find_barcode_period(input)
        assert result == expected

    @mark.it("barcode length 3 alredy in most efficient form")
    def test_10(self):
        input = "gbr"
        expected = 3
        result = find_barcode_period(input)
        assert result == expected

    @mark.it("test data 1")
    def test_1(self):
        input = "o??v???y"
        expected = 5
        result = find_barcode_period(input)
        assert result == expected

    @mark.it("test data 2")
    def test_2(self):
        input = "??bg?v??"
        expected = 4
        result = find_barcode_period(input)
        assert result == expected

    @mark.it("test data 3")
    def test_6(self):
        input = "?rv"
        expected = 2
        result = find_barcode_period(input)
        assert result == expected

    @mark.it("test data 4")
    def test_7(self):
        input = "rgbrgbrgbr"
        expected = 3
        result = find_barcode_period(input)
        assert result == expected


class Testpart_1:
    @mark.it("puzzle input")
    def test_1(self, puzzle_input):
        expected = 8046
        result = part_1(puzzle_input)
        assert result == expected


class Testpart_2:
    @mark.it("puzzle input")
    def test_1(self, puzzle_input):
        expected = 1855
        result = part_2(puzzle_input)
        assert result == expected
