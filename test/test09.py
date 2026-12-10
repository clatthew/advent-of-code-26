from pytest import fixture, mark
from src.day01 import get_input
from src.day09 import (
    add_blocker_frame,
    get_position_factor,
    get_print_time,
    add_trace,
    part_1,
    fix_mainboard,
    fill_mainboard,
    # steps_to_pos,
    get_next_pos,
    get_candidates,
    remove_blocker_frame,
    part_2,
    len_circuit_from,
    sub_loop_in_mainboard_2,
)


@fixture
def puzzle_input():
    return get_input("input/day09.txt")


@fixture
def mainboard_1():
    return [
        "F-7",
        "|#|",
        "L-J",
    ]


@fixture
def mainboard_2():
    return [
        "..........",
        ".|.F..|...",
        "..|....-..",
        "...L.F-..J",
        "L...#...-.",
        ".....-...|",
        "..7#L..|..",
        "|.........",
        "..||..-.-.",
        "..........",
    ]


@fixture
def mainboard_3():
    return [
        "...#..",
        "......",
        "F...F.",
        "L..7..",
        "......",
        "...#..",
    ]


@fixture
def mainboard_3_filled():
    return [
        "F-7#F7",
        "L.....",
        "F..JF.",
        "L..7..",
        "F.....",
        "L-J#LJ",
    ]


@fixture
def mainboard_2_filled():
    return [
        "F7F-.....7",
        "|||F..|L..",
        "..||FJL-..",
        "...LJF-..J",
        "L..7#L..-7",
        "F..JF-.F7|",
        "|F7#L..|||",
        "|||F...JLJ",
        "||||..---7",
        "LJLJL----J",
    ]


class Testadd_blocker_frame:
    @mark.it("Add frame to 3x3 mainboard")
    def test_1(self, mainboard_1):
        expected = [
            "#####",
            "#F-7#",
            "#|#|#",
            "#L-J#",
            "#####",
        ]
        result = add_blocker_frame(mainboard_1)
        assert result == expected

    @mark.it("Add frame to 12x12 mainboard")
    def test_2(self, mainboard_2):
        expected = [
            "############",
            "#..........#",
            "#.|.F..|...#",
            "#..|....-..#",
            "#...L.F-..J#",
            "#L...#...-.#",
            "#.....-...|#",
            "#..7#L..|..#",
            "#|.........#",
            "#..||..-.-.#",
            "#..........#",
            "############",
        ]
        result = add_blocker_frame(mainboard_2)
        assert result == expected


class Testget_position_factor:
    @mark.it("Top left corner has pf 1")
    def test_1(self):
        coords = (0, 0)
        expected = 1
        result = get_position_factor(*coords)
        assert result == expected

    @mark.it("Cell in 26th row, 3rd col has pf 2026")
    def test_2(self):
        coords = (25, 2)
        expected = 2026
        result = get_position_factor(*coords)
        assert result == expected


class Testget_print_time:
    @mark.it("Example tiny mainboard takes 50104us to print")
    def test_1(self, mainboard_1):
        expected = 50104
        result = get_print_time(mainboard_1)
        assert result == expected

    @mark.it("Example 12x12 mainboard takes 1853455us to print")
    def test_2(self, mainboard_2_filled):
        expected = 1853455
        result = get_print_time(mainboard_2_filled)
        assert result == expected


class Testadd_trace:
    @mark.it("adds up-down connection")
    def test_1(self):
        inputs = {
            "mainboard": [
                "#####",
                "#.7.#",
                "#|.|#",
                "#.L.#",
                "#####",
            ],
            "row": 2,
            "col": 2,
        }

        expected = "|"
        result = add_trace(**inputs)
        assert result == expected

    @mark.it("adds left-right connection")
    def test_2(self):
        inputs = {
            "mainboard": [
                "#####",
                "#.-.#",
                "#-.J#",
                "#.-.#",
                "#####",
            ],
            "row": 2,
            "col": 2,
        }
        expected = "-"
        result = add_trace(**inputs)
        assert result == expected

    @mark.it("adds left-up connection")
    def test_3(self):
        inputs = {
            "mainboard": [
                "#####",
                "#.7.#",
                "#-.|#",
                "#.#.#",
                "#####",
            ],
            "row": 2,
            "col": 2,
        }
        expected = "J"
        result = add_trace(**inputs)
        assert result == expected

    @mark.it("no connection added with multiple possibilities")
    def test_4(self):
        inputs = {
            "mainboard": [
                "#####",
                "#.7.#",
                "#-.-#",
                "#.#.#",
                "#####",
            ],
            "row": 2,
            "col": 2,
        }
        expected = None
        result = add_trace(**inputs)
        assert result == expected

    @mark.it("adds F to top left corner")
    def test_5(self):
        inputs = {
            "mainboard": [
                "#####",
                "#.7.#",
                "#...#",
                "#.#.#",
                "#####",
            ],
            "row": 1,
            "col": 1,
        }
        expected = "F"
        result = add_trace(**inputs)
        assert result == expected

    @mark.it("adds J to bottom right corner")
    def test_6(self):
        inputs = {
            "mainboard": [
                "#####",
                "#.7.#",
                "#-..#",
                "#...#",
                "#####",
            ],
            "row": 3,
            "col": 3,
        }
        expected = "J"
        result = add_trace(**inputs)
        assert result == expected


class Testfix_mainboard:
    @mark.it("Correctly fixes the example 6x6 mainboard")
    def test_1(self, mainboard_3, mainboard_3_filled):
        result = fix_mainboard(mainboard_3)
        assert result == mainboard_3_filled

    @mark.it("Correctly fixes the example 10x10 mainboard")
    def test_2(self, mainboard_2, mainboard_2_filled):
        result = fix_mainboard(mainboard_2)
        assert result == mainboard_2_filled


class Testpart_1:
    @mark.it("Correct print time for the example 10x10 mainboard")
    def test_1(self, mainboard_2):
        expected = 1853455
        result = part_1(mainboard_2)
        assert result == expected

    @mark.it("Correct print time for the example 6x6 mainboard")
    def test_2(self, mainboard_3):
        expected = 290521
        result = part_1(mainboard_3)
        assert result == expected

    @mark.it("Correct print time for the tiny example mainboard")
    def test_3(self):
        mainboard = [
            "F-7",
            "|#|",
            "L-J",
        ]
        expected = 50104
        result = part_1(mainboard)
        assert result == expected

    @mark.it("Puzzle input")
    def test_4(self, puzzle_input):
        expected = 8023509727
        result = part_1(puzzle_input)
        assert result == expected


class Testfill_mainboard:
    # @mark.skip
    def test_1(self, mainboard_3):
        expected = [
            "########",
            "#F-7#F7#",
            "#L7|FJ|#",
            "#FJLJFJ#",
            "#L7F7L7#",
            "#FJ|L7|#",
            "#L-J#LJ#",
            "########",
        ]
        result = fill_mainboard(add_blocker_frame(mainboard_3))
        assert result == expected

    @mark.skip
    @mark.it("Tiny example")
    def test_2(self):
        mainboard = ["F-7", ".#.", "L-J"]
        expected = ["F-7", "|#|", "L-J"]
        result = remove_blocker_frame(fill_mainboard(add_blocker_frame(mainboard)))
        assert result == expected

    @mark.skip
    @mark.it("Slightly bigger example")
    def test_3(self):
        mainboard = [
            "...7",
            "|...",
            "....",
            "....",
        ]
        expected = [
            "F--7",
            "|F-J",
            "|L-7",
            "L--J",
        ]
        result = remove_blocker_frame(fill_mainboard(add_blocker_frame(mainboard)))
        assert result == expected


class Testlen_circuit_from:
    @mark.it("Identifies circuit length 6")
    def test_1(self):
        mainboard = [
            "########",
            "#F-7#F7#",
            "#L-JFJ|#",
            "#F--JFJ#",
            "#L--7L7#",
            "#F-7L7|#",
            "#L-J#LJ#",
            "########",
        ]
        expected = 6
        result = len_circuit_from(mainboard, (1, 1), 31)
        assert result == expected

    @mark.it("Identifies circuit length 22")
    def test_2(self):
        mainboard = [
            "########",
            "#F-7#F7#",
            "#L-JFJ|#",
            "#F--JFJ#",
            "#L--7L7#",
            "#F-7L7|#",
            "#L-J#LJ#",
            "########",
        ]
        expected = 22
        result = len_circuit_from(mainboard, (3, 1), 31)
        assert result == expected

    @mark.it("Returns None for non-circuit")
    def test_3(self):
        mainboard = [
            "########",
            "#F-7#F7#",
            "#L-JFJ|#",
            "#F.-JFJ#",
            "#L--7L7#",
            "#F-7L7|#",
            "#L-J#LJ#",
            "########",
        ]
        expected = None
        result = len_circuit_from(mainboard, (3, 1), 31)
        assert result == expected


class Testsub_loop_in_mainboard_2:
    @mark.it("Returns true for mainboard with sub-loops")
    def test_3(self):
        mainboard = [
            "########",
            "#F-7#F7#",
            "#L-JFJ|#",
            "#F.-JFJ#",
            "#L--7L7#",
            "#F-7L7|#",
            "#L-J#LJ#",
            "########",
        ]
        expected = True
        result = sub_loop_in_mainboard_2(mainboard)
        assert result == expected

    @mark.it("Returns false for mainboard with single circuit")
    def test_2(self):
        mainboard = [
            "########",
            "#F-7#F7#",
            "#L7|FJ|#",
            "#FJLJFJ#",
            "#L7F7L7#",
            "#FJ|L7|#",
            "#L-J#LJ#",
            "########",
        ]
        expected = False
        result = sub_loop_in_mainboard_2(mainboard)
        assert result == expected


# class Teststeps_to_pos:
#     @mark.it("Correctly identifies circuit size 6")
#     def test_1(self):
#         mainboard = [
#             "########",
#             "#F-7#F7#",
#             "#L-JFJ|#",
#             "#F--JFJ#",
#             "#L--7L7#",
#             "#F-7L7|#",
#             "#L-J#LJ#",
#             "########",
#         ]
#         c_pos = (1, 1)
#         next_pos = get_next_pos(mainboard, c_pos)
#         expected = 6
#         result = steps_to_pos(mainboard, c_pos, c_pos, next_pos)
#         assert result == expected

#     @mark.it("Correctly identifies circuit size 22")
#     def test_2(self):
#         mainboard = [
#             "########",
#             "#F-7#F7#",
#             "#L-JFJ|#",
#             "#F--JFJ#",
#             "#L--7L7#",
#             "#F-7L7|#",
#             "#L-J#LJ#",
#             "########",
#         ]
#         c_pos = (3, 4)
#         next_pos = get_next_pos(mainboard, c_pos)
#         expected = 22
#         result = steps_to_pos(mainboard, c_pos, c_pos, next_pos)
#         assert result == expected


class Testget_candidates:
    @mark.it("Identifies one option, only one possible")
    def test_1(self, mainboard_2):
        expected = ["|"]
        result = get_candidates(mainboard_2, 1, 2)
        assert result == expected

    @mark.it("Identifies one option, due to 2 existing connections")
    def test_2(self, mainboard_2):
        expected = ["-"]
        result = get_candidates(mainboard_2, 8, 7)
        assert result == expected

    @mark.it("Identifies two possible options")
    def test_3(self, mainboard_2):
        expected = ["-", "7"]
        result = get_candidates(mainboard_2, 6, 5)
        assert result == expected


a = [
    "..........",
    ".|.F..|...",
    "..|....-..",
    "...L.F-..J",
    "L...#...-.",
    ".....-...|",
    "..7#L..|..",
    "|.........",
    "..||..-.-.",
    "..........",
]


class Testpart_2:
    # @mark.skip
    def test_puzzle_input(self, puzzle_input):
        expected = 8776825166
        result = part_2(puzzle_input)
        assert result == expected

    def test_1(self, mainboard_3):
        expected = 662985
        result = part_2(mainboard_3)
        assert result == expected
