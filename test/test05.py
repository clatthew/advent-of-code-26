from pytest import fixture, mark
from src.day05 import (
    p_ary,
    push_buttons,
    sort_buttons,
    find_every_number,
    part_1,
    part_2,
    find_every_number_2,
)


@fixture
def puzzle_input():
    with open("input/day05.txt", "r") as f:
        buttons = f.read()
    buttons = buttons.split(" ")
    return [button[1:-1] for button in buttons]


class Testp_ary:
    @mark.it("8 -> 10")
    def test_1(self):
        input = 8
        expected = 10
        result = p_ary(input)
        assert result == expected

    @mark.it("9 -> 11")
    def test_2(self):
        input = 9
        expected = 11
        result = p_ary(input)
        assert result == expected

    @mark.it("65 -> 101")
    def test_3(self):
        input = 65
        expected = 101
        result = p_ary(input)
        assert result == expected

    @mark.it("42 -> 52")
    def test_4(self):
        input = 42
        expected = 52
        result = p_ary(input)
        assert result == expected


class Testpush_buttons:
    @mark.it("no buttons pushed")
    def test_0(self):
        button_seq = []
        expected = 0
        result = push_buttons(button_seq)
        assert result == expected

    # @mark.skip
    @mark.it("test data 00")
    def test_00(self):
        button_seq = ["9", "/2", "bksp"]
        expected = 0
        result = push_buttons(button_seq)
        assert result == expected

    # @mark.skip
    @mark.it("test data 1")
    def test_1(self):
        button_seq = ["9", "oct", "bksp"]
        expected = 1
        result = push_buttons(button_seq)
        assert result == expected

    @mark.it("test data with skips")
    def test_7(self):
        button_seq = ["5", "", "5"]
        expected = 55
        result = push_buttons(button_seq)
        assert result == expected

    # @mark.skip
    @mark.it("test data 999")
    def test_2(self):
        button_seq = ["9", "9", "9"]
        expected = 999
        result = push_buttons(button_seq)
        assert result == expected

    # @mark.skip
    @mark.it("test data 729")
    def test_3(self):
        button_seq = ["9", "*9", "*9"]
        expected = 729
        result = push_buttons(button_seq)
        assert result == expected

    # @mark.skip
    @mark.it("test data 119")
    def test_4(self):
        button_seq = ["9", "oct", "9"]
        expected = 119
        result = push_buttons(button_seq)
        assert result == expected

    # @mark.skip
    @mark.it("test data 89")
    def test_5(self):
        button_seq = ["9", "*9", "1->9"]
        expected = 89
        result = push_buttons(button_seq)
        assert result == expected

    # @mark.skip
    @mark.it("test data 36")
    def test_6(self):
        button_seq = ["9", "/2", "*9"]
        expected = 36
        result = push_buttons(button_seq)
        assert result == expected

    @mark.it("Doesn't allow button press which has more than 4 digits")
    def test_8(self):
        button_seq = ["5", "5", "5", "5", "*2"]
        expected = 5555
        result = push_buttons(button_seq)
        assert result == expected


class Testsort_buttons:
    @mark.it("sorts numbers and operations into separate lists")
    def test_1(self):
        buttons = ["9", "*9", "/2", "1->9", "7", "oct", "bksp"]
        e_num = ["9", "7"]
        e_op = ["", "*9", "/2", "1->9", "oct", "bksp"]
        r_num, r_op = sort_buttons(buttons)
        assert e_num == r_num
        assert e_op == r_op


class Testfind_every_number:
    @mark.it("test data")
    def test_1(self):
        buttons = ["9", "*9", "/2", "1->9", "oct", "bksp"]
        expected = [
            0,
            1,
            2,
            4,
            5,
            8,
            9,
            11,
            13,
            36,
            40,
            49,
            81,
            89,
            99,
            119,
            121,
            143,
            729,
            819,
            891,
            999,
        ]
        result = sorted(find_every_number(*sort_buttons(buttons)))
        assert result == expected


class Testpart_1:
    @mark.it("test data")
    def test_1(self):
        buttons = ["9", "*9", "/2", "1->9", "oct", "bksp"]
        expected = 4268
        result = part_1(buttons)
        assert result == expected

    # @mark.skip
    @mark.it("puzzle input")
    def test_p_1_puzzle(self, puzzle_input):
        expected = 20946
        result = part_1(puzzle_input)
        assert result == expected


class Testfind_every_number_2:
    @mark.it("1-button example")
    def test_1(self):
        buttons = ["5"]
        expected = [0, 5, 55, 555, 5555]
        result = sorted(find_every_number_2([0], buttons, [0]))
        assert result == expected


class Testpart_2:
    @mark.it("test data")
    def test_1(self):
        buttons = ["9", "*9", "/2", "1->9", "oct", "bksp"]
        expected = 35332647
        result = part_2(buttons)
        assert result == expected

    # @mark.skip
    @mark.it("puzzle input")
    def test_p_2_puzzle(self, puzzle_input):
        expected = 38466243
        result = part_2(puzzle_input)
        assert result == expected
