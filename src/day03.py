def squares_from_corner(subgrid: list[str]) -> int:
    candidates = []
    for j, cell in enumerate(subgrid[0][1:], 1):
        if cell == "#":
            candidates.append(j)
    candidates = [i for i in candidates if i < min(len(subgrid), len(subgrid[0]))]
    squares = 0
    for candidate in candidates:
        if subgrid[candidate][0] != "#":
            continue
        if subgrid[candidate][candidate] == "#":
            squares += 1
    return squares


def part_1(grid: list[str]) -> int:
    squares = 0
    for i, row in enumerate(grid[:-1]):
        for j, cell in enumerate(row[:-1]):
            if cell != "#":
                continue
            subgrid = [row[j:] for row in grid[i:]]
            squares += squares_from_corner(subgrid)
    return squares


# my part 2 doesn't actually work for all test cases... but somehow got the right answer for the puzzle input

square_ids = []  # contains tuples of top-left corner and first clockwise vector


def make_square_id(A, B, C, D):
    corners = [A, B, C, D]
    top_left = A
    top_left_dist = sum([i**2 for i in A])
    top_left_index = 0
    for i, corner in enumerate(corners[1:], 1):
        corner_dist = sum([i**2 for i in corner])
        if corner_dist >= top_left_dist:
            continue
        if corner_dist == top_left_dist and corner[0] >= top_left[0]:
            continue
        top_left = corner
        top_left_dist = corner_dist
        top_left_index = i
    next_corner = corners[(top_left_index + 1) % 4]
    vector = [next_corner[0] - top_left[0], next_corner[1] - top_left[1]]
    return (top_left, vector)


def complete_square(A: list[int], B: list[int]) -> tuple[list[int], list[int]]:
    """
    take two corners of a square and return the other two
    """
    AB = [B[0] - A[0], B[1] - A[1]]
    AC = [AB[0] + AB[1], AB[1] - AB[0]]
    AD = [AB[1], -AB[0]]
    C = [A[0] + AC[0], A[1] + AC[1]]
    D = [A[0] + AD[0], A[1] + AD[1]]
    return C, D


def squares_from_corner_2(A: list[int], grid: list[str]) -> int:
    """
    iterate through corners below and to the right of c1 to see if they make complete squares
    """
    squares = 0
    for i, row in enumerate(grid[A[0] : -1], A[0]):
        for j, cell in enumerate(row[A[1] :], A[1]):
            if cell != "#":
                continue
            B = [i, j]
            if B == A:
                continue
            C, D = complete_square(A, B)
            if C[0] < 0 or C[1] < 0 or D[0] < 0 or D[1] < 0:
                continue
            try:
                if grid[C[0]][C[1]] + grid[D[0]][D[1]] != "##":
                    continue
            except IndexError:
                continue
            id = make_square_id(A, B, C, D)
            if id in square_ids:
                continue
            square_ids.append(id)
            squares += 1
    return squares


def part_2(grid: list[str]) -> int:
    squares = 0
    for i, row in enumerate(grid):
        for j, cell in enumerate(row):
            if cell != "#":
                continue
            squares += squares_from_corner_2([i, j], grid)
    return squares
