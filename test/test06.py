from pytest import fixture, mark
from src.day01 import get_input
from src.day06 import (
    part_1,
    prep_instruction,
    build_triangle,
    get_indices,
    prep_instructions,
    fill_connection_triangle,
    sort_vertices,
    build_sub_triangle,
    connections_to,
    part_2,
    get_adjacents,
    rotate,
)


@fixture
def puzzle_input():
    return get_input("input/day06.txt")


@fixture
def test_input():
    return [
        "7-8",
        "6-9,8",
        "1-4,6",
        "5-7,6,2",
        "9-2,4",
        "3-1",
        "8-3",
    ]


@fixture
def test_5x5_input():
    return [
        "16-26",
        "10-18",
        "100-7",
        "5-13",
        "9-3",
        "16-10",
        "10-100",
        "100-5",
        "5-9",
        "26-19",
        "18-23",
        "7-22",
        "13-17",
        "3-6",
        "26-18",
        "18-7",
        "7-13",
        "13-3",
        "19-1",
        "23-15",
        "22-4",
        "17-2",
        "6-24",
        "19-23",
        "23-22",
        "22-17",
        "17-6",
        "1-11",
        "15-27",
        "4-12",
        "2-8",
        "24-14",
        "1-15",
        "15-4",
        "4-2",
        "2-24",
        "11-27",
        "27-12",
        "12-8",
        "8-14",
    ]


@fixture
def test_7x7_input():
    return [
        "24-13",
        "7-14",
        "37-1",
        "4-39",
        "28-48",
        "33-19",
        "23-49",
        "24-7",
        "7-37",
        "37-4",
        "4-28",
        "28-33",
        "33-23",
        "13-32",
        "14-36",
        "1-2",
        "39-30",
        "48-12",
        "19-45",
        "49-3",
        "13-14",
        "14-1",
        "1-39",
        "39-48",
        "48-19",
        "19-49",
        "32-17",
        "36-20",
        "2-22",
        "30-29",
        "12-40",
        "45-5",
        "3-8",
        "32-36",
        "36-2",
        "2-30",
        "30-12",
        "12-45",
        "45-3",
        "17-10",
        "20-26",
        "22-43",
        "29-41",
        "40-9",
        "5-11",
        "8-27",
        "17-20",
        "20-22",
        "22-29",
        "29-40",
        "40-5",
        "5-8",
        "10-21",
        "26-31",
        "43-44",
        "41-6",
        "9-35",
        "11-42",
        "27-15",
        "10-26",
        "26-43",
        "43-41",
        "41-9",
        "9-11",
        "11-27",
        "21-18",
        "31-38",
        "44-46",
        "6-16",
        "35-25",
        "42-47",
        "15-34",
        "21-31",
        "31-44",
        "44-6",
        "6-35",
        "35-42",
        "42-15",
        "18-38",
        "38-46",
        "46-16",
        "16-25",
        "25-47",
        "47-34",
    ]


class Testprep_instruction:
    @mark.it("test data 7-8")
    def test_2(self):
        instruction = "7-8"
        e_num = 7
        e_conn = [8]
        r_num, r_conn = prep_instruction(instruction)
        assert r_num == e_num
        assert r_conn == e_conn

    @mark.it("test data 5-7,6,2")
    def test_1(self):
        instruction = "5-7,6,2"
        e_num = 5
        e_conn = [7, 6, 2]
        r_num, r_conn = prep_instruction(instruction)
        assert r_num == e_num
        assert r_conn == e_conn


class Testget_indices:
    @mark.it("finds correct dimension of test input")
    def test_1(self, test_input):
        instructions = prep_instructions(test_input)
        expected = [1, 2, 3, 4, 5, 6, 7, 8, 9]
        result = get_indices(instructions)
        assert result == expected

    @mark.it("finds correct dimension of non-consecutive input")
    def test_2(self, test_input):
        instructions = [
            "7-8",
            "6-22,8",
            "1-4,6",
            "5-7,6,2",
            "22-2,4",
            "3-1",
            "8-3",
        ]
        instructions = prep_instructions(instructions)
        expected = [1, 2, 3, 4, 5, 6, 7, 8, 22]
        result = get_indices(instructions)
        assert result == expected


class Testbuild_triangle:
    @mark.it("1x1 triangle")
    def test_1(self):
        expected = [[False]]
        result = build_triangle(1)
        assert result == expected

    @mark.it("5x5 triangle")
    def test_2(self):
        expected = [
            [False],
            [False, False],
            [False, False, False],
            [False, False, False, False],
            [False, False, False, False, False],
        ]
        result = build_triangle(5)
        assert result == expected


class Testfill_connection_triangle:
    @mark.it("1x1 triangle, no connection")
    def test_1(self):
        triangle = [[False]]
        instructions = []
        expected = [[False]]
        result = fill_connection_triangle(triangle, instructions)
        assert result == expected

    @mark.it("3x3 triangle")
    def test_2(self):
        triangle = [
            [False],
            [False, False],
            [False, False, False],
        ]
        instructions = [(1, [2, 3])]
        expected = [
            [False],
            [True, False],
            [True, False, False],
        ]
        result = fill_connection_triangle(triangle, instructions)
        assert result == expected

    @mark.it("test input")
    def test_3(self, test_input):
        expected = [
            [False],
            [False, False],
            [True, False, False],
            [True, False, False, False],
            [False, True, False, False, False],
            [True, False, False, False, True, False],
            [False, False, False, False, True, False, False],
            [False, False, True, False, False, True, True, False],
            [False, True, False, True, False, True, False, False, False],
        ]
        triangle = [
            [False],
            [False, False],
            [False, False, False],
            [False, False, False, False],
            [False, False, False, False, False],
            [False, False, False, False, False, False],
            [False, False, False, False, False, False, False],
            [False, False, False, False, False, False, False, False],
            [False, False, False, False, False, False, False, False, False],
        ]
        result = fill_connection_triangle(triangle, prep_instructions(test_input))
        assert result == expected


class Testsort_vertices:
    @mark.it("test input")
    def test_1(self):
        e_corners = [2, 3, 4, 7]
        e_edges = [1, 5, 8, 9]
        e_middles = [6]
        triangle = [
            [False],
            [False, False],
            [True, False, False],
            [True, False, False, False],
            [False, True, False, False, False],
            [True, False, False, False, True, False],
            [False, False, False, False, True, False, False],
            [False, False, True, False, False, True, True, False],
            [False, True, False, True, False, True, False, False, False],
        ]
        r_corners, r_edges, r_middles = sort_vertices(triangle)
        assert sorted(r_corners) == e_corners
        assert sorted(r_edges) == e_edges
        assert sorted(r_middles) == e_middles


class Testbuild_sub_triangle:
    @mark.it("returns 1x1 triangle from 3x3 input")
    def test_1(self):
        expected = [[False]]
        triangle = [
            [False],
            [False, False],
            [False, False, False],
            [False, False, False, False],
            [False, False, False, False, False],
            [False, False, False, False, False, False],
            [False, False, False, False, False, False, False],
            [False, False, False, False, False, False, False, False],
            [False, False, False, False, False, False, False, False, False],
        ]
        middles = [6]
        result = build_sub_triangle(triangle, middles)
        assert result == expected

    @mark.it("returns 3x3 triangle from 5x5 input")
    def test_2(self):
        expected = [
            [False],
            [True, False],
            [False, False, False],
            [False, False, True, False],
            [False, True, False, False, False],
            [True, False, False, True, False, False],
            [False, False, True, False, False, False, False],
            [False, True, True, False, False, True, False, False],
            [False, False, False, False, True, False, True, True, False],
        ]
        triangle = [
            [False],
            [False, False],
            [False, False, False],
            [False, True, False, False],
            [False, False, False, False, False],
            [False, False, True, False, False, False],
            [False, False, False, False, False, False, False],
            [False, True, False, False, False, False, False, False],
            [False, False, True, False, True, False, False, False, False],
            [False, False, False, False, False, False, False, False, False, False],
            [
                True,
                False,
                False,
                False,
                False,
                False,
                False,
                False,
                False,
                False,
                False,
            ],
            [
                False,
                False,
                False,
                True,
                False,
                False,
                False,
                True,
                False,
                False,
                False,
                False,
            ],
            [
                False,
                False,
                True,
                False,
                True,
                False,
                True,
                False,
                False,
                False,
                False,
                False,
                False,
            ],
            [
                False,
                False,
                False,
                False,
                False,
                False,
                False,
                True,
                False,
                False,
                False,
                False,
                False,
                False,
            ],
            [
                True,
                False,
                False,
                True,
                False,
                False,
                False,
                False,
                False,
                False,
                False,
                False,
                False,
                False,
                False,
            ],
            [
                False,
                False,
                False,
                False,
                False,
                False,
                False,
                False,
                False,
                True,
                False,
                False,
                False,
                False,
                False,
                False,
            ],
            [
                False,
                True,
                False,
                False,
                False,
                True,
                False,
                False,
                False,
                False,
                False,
                False,
                True,
                False,
                False,
                False,
                False,
            ],
            [
                False,
                False,
                False,
                False,
                False,
                False,
                True,
                False,
                False,
                True,
                False,
                False,
                False,
                False,
                False,
                False,
                False,
                False,
            ],
            [
                True,
                False,
                False,
                False,
                False,
                False,
                False,
                False,
                False,
                False,
                False,
                False,
                False,
                False,
                False,
                False,
                False,
                False,
                False,
            ],
            [
                False,
                False,
                False,
                True,
                False,
                False,
                True,
                False,
                False,
                False,
                False,
                False,
                False,
                False,
                False,
                False,
                True,
                False,
                False,
                False,
            ],
            [
                False,
                False,
                False,
                False,
                False,
                False,
                False,
                False,
                False,
                False,
                False,
                False,
                False,
                False,
                True,
                False,
                False,
                True,
                True,
                True,
                False,
            ],
            [
                False,
                True,
                False,
                False,
                False,
                True,
                False,
                False,
                False,
                False,
                False,
                False,
                False,
                True,
                False,
                False,
                False,
                False,
                False,
                False,
                False,
                False,
            ],
            [
                False,
                False,
                False,
                False,
                False,
                False,
                False,
                False,
                False,
                False,
                False,
                False,
                False,
                False,
                False,
                True,
                False,
                True,
                True,
                False,
                False,
                False,
                False,
            ],
            [
                False,
                False,
                False,
                False,
                False,
                False,
                False,
                False,
                False,
                False,
                True,
                True,
                False,
                False,
                True,
                False,
                False,
                False,
                False,
                False,
                False,
                False,
                False,
                False,
            ],
            [
                False,
                False,
                False,
                False,
                True,
                False,
                True,
                False,
                False,
                True,
                False,
                False,
                False,
                False,
                False,
                False,
                False,
                False,
                False,
                False,
                False,
                False,
                False,
                False,
                False,
            ],
        ]
        middles = [2, 4, 7, 13, 15, 17, 18, 20, 21]
        result = build_sub_triangle(triangle, middles)
        assert result == expected


class Testpart_1:
    # @mark.skip
    @mark.it("test input")
    def test_1(self, test_input):
        expected = 6
        result = part_1(test_input)
        assert result == expected

    # @mark.skip
    @mark.it("5x5 triangle")
    def test_2(self, test_5x5_input):
        expected = 22
        result = part_1(test_5x5_input)
        assert result == expected

    # @mark.skip
    @mark.it("puzzle input")
    def test_puzzle_input(self, puzzle_input):
        expected = 1079
        result = part_1(puzzle_input)
        assert result == expected


class Testconnections_to:
    @mark.it("3x3 triangle 1")
    def test_1(self):
        triangle = [
            [False],
            [True, False],
            [True, False, False],
        ]
        target = 1
        expected = [2, 3]
        result = connections_to(target, triangle)
        assert result == expected

    @mark.it("3x3 triangle 3")
    def test_2(self):
        triangle = [
            [False],
            [True, False],
            [True, False, False],
        ]
        target = 3
        expected = [1]
        result = connections_to(target, triangle)
        assert result == expected

    @mark.it("9x9 triangle 3")
    def test_3(self):
        triangle = [
            [False],
            [True, False],
            [False, False, False],
            [False, False, True, False],
            [False, True, False, False, False],
            [True, False, False, True, False, False],
            [False, False, True, False, False, False, False],
            [False, True, True, False, False, True, False, False],
            [False, False, False, False, True, False, True, True, False],
        ]
        target = 3
        expected = [4, 7, 8]
        result = connections_to(target, triangle)
        assert result == expected

    @mark.it("9x9 triangle 8")
    def test_4(self):
        triangle = [
            [False],
            [True, False],
            [False, False, False],
            [False, False, True, False],
            [False, True, False, False, False],
            [True, False, False, True, False, False],
            [False, False, True, False, False, False, False],
            [False, True, True, False, False, True, False, False],
            [False, False, False, False, True, False, True, True, False],
        ]
        target = 8
        expected = [2, 3, 6, 9]
        result = connections_to(target, triangle)
        assert result == expected


class Testpart_2:
    @mark.it("ehhe")
    def test_1(self, puzzle_input):
        expected = [31, 40]
        result = part_2(puzzle_input)
        assert result == expected


class Testget_adjacents:
    def test_1(self):
        grid = [
            [0, 0, 0, 4, 0, 0, 0],
            [0, 14, 1, 39, 48, 19, 49],
            [0, 36, 2, 30, 12, 45, 3],
            [17, 20, 22, 29, 40, 5, 8],
            [0, 26, 43, 41, 9, 11, 27],
            [0, 31, 44, 6, 35, 42, 15],
            [0, 38, 46, 16, 25, 47, 34],
        ]
        row = 0
        col = 2
        expected = [1, 4]
        result = sorted(get_adjacents(row, col, grid))
        assert result == expected


class Testrotate:
    def test_1(self):
        grid = [[5, 4, 3], [7, 9, 8], [1, 2, 6]]
        expected = [[1, 7, 5], [2, 9, 4], [6, 8, 3]]
        result = rotate(grid)
        assert result == expected
