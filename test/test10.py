from pytest import fixture, mark
from src.day01 import get_input
from pprint import pprint
from src.day10 import distance_to_shelter, part_1, distance_to_shelter_bm


@fixture
def puzzle_input():
    regions: list[list[str]] = []
    rows = get_input("input/day10.txt")
    last_row_len = 0
    for row in rows:
        if not row:
            continue
        row_len = len(row)
        if row != "#" * row_len or row_len == last_row_len:
            regions[-1].append(row)
        else:
            regions.append([row])
        last_row_len = row_len
    return regions


@fixture
def test_regions():
    return [
        [
            "###################",
            "#@#...#@....#@....#",
            "#.#.#.#.###.#.#####",
            "#...#.#.#.#.#.#...#",
            "#.#####.#.#.#.#.#.#",
            "#....S#...#S#...#S#",
            "###################",
        ],
        [
            "#########################",
            "#@..#.#@....#@..#.#@....#",
            "#.###.#.#####.#.#.#####.#",
            "#.....#.#...#.#.#.#.#...#",
            "#####.#.#.###.###.#.#.###",
            "#....S#....S#....S#....S#",
            "#########################",
        ],
        [
            "#########################",
            "#@..#...#@....#.#@......#",
            "#.#.#.#.#.#####.#.#.#####",
            "#.#...#.#.#.....#.#.....#",
            "#.#######.#.###.#.#####.#",
            "#...#...#.#...#.#.#...#.#",
            "#.#.#.###.###.#.#.###.#.#",
            "#.#....S#.....#S#...#..S#",
            "#########################",
        ],
    ]


class Testdistance_to_shelter:
    @mark.it("Test region 1 robot 1")
    def test_1(self, test_regions):
        expected = 8
        result = distance_to_shelter(test_regions[0], (1, 1), (1, 1))
        assert result == expected

    @mark.it("Test region 1 robot 2")
    def test_2(self, test_regions):
        expected = 8
        result = distance_to_shelter(test_regions[0], (1, 7), (1, 7))
        assert result == expected
        assert result == expected

    @mark.it("Test region 1 robot 3")
    def test_3(self, test_regions):
        expected = 12
        result = distance_to_shelter(test_regions[0], (1, 13), (1, 13))
        assert result == expected


class Testpart_1:
    @mark.it("Correct product for example regions")
    def test_1(self, test_regions):
        expected = 48384
        result = part_1(test_regions)
        assert result == expected

    @mark.it("Correct product for example regions")
    def test_2(self, puzzle_input):
        expected = 48384
        result = part_1(puzzle_input)
        assert result == expected


class Testdistance_to_shelter_bm:
    # @mark.skip
    @mark.it("Correct distance for test region 1")
    def test_1(self, test_regions):
        expected = 21
        r_pos = [(1, 1), (1, 7), (1, 13)]
        result = distance_to_shelter_bm(test_regions[0], r_pos, [])
        assert result == expected

    @mark.skip
    @mark.it("Easier example")
    def test_2(self):
        region = [
            "#########",
            "#@...S#@#",
            "#######.#",
            "#######.#",
            "#######S#",
            "#########",
        ]
        r_pos = [(1, 1), (1, 7)]
        expected = 7
        result = distance_to_shelter_bm(region, r_pos, [])
        assert result == expected
