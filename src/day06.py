from typing import Any
from pprint import pprint
from random import choice


def prep_instruction(instruction: str) -> tuple[int, list[int]]:
    instruction_list = instruction.split("-")
    return int(instruction_list[0]), [int(i) for i in instruction_list[1].split(",")]


def prep_instructions(instructions: list[str]) -> list[tuple[int, list[int]]]:
    return [prep_instruction(instruction) for instruction in instructions]


def get_indices(instructions: list[tuple[int, list[int]]]) -> list[int]:
    numbers = []
    for number, connections in instructions:
        for candidate in [number] + connections:
            if candidate in numbers:
                continue
            numbers.append(candidate)
    return sorted(numbers)


def build_triangle(dim: int, fill: Any = False) -> list[list[Any]]:
    return [[fill for _ in range(i + 1)] for i in range(dim)]


def fill_connection_triangle(
    empty_triangle: list[list[bool]], instructions: list[tuple[int, list[int]]]
) -> list[list[bool]]:
    for number, connections in instructions:
        for connection in connections:
            pair = sorted([number, connection])
            empty_triangle[pair[1] - 1][pair[0] - 1] = True
    return empty_triangle


def sort_vertices(triangle: list[list[bool]]) -> tuple[list[int], list[int], list[int]]:
    """
    returns corners, edges, middles. Min 3x3 grid.
    """
    corners = []
    edges = []
    middles = []
    connections_h = [sum(row) for row in triangle]
    connections_v = [
        sum([row[i] for row in triangle[i:]]) for i, _ in enumerate(triangle)
    ]
    connections = [i + j for i, j in zip(connections_h, connections_v)]
    for vertex, no_connections in enumerate(connections, 1):
        if no_connections == 4:
            middles.append(vertex)
        elif no_connections == 3:
            edges.append(vertex)
        elif no_connections == 2:
            corners.append(vertex)
        else:
            raise AssertionError(f"vertex {vertex} isn't part of a 2d grid")
    return corners, edges, middles


def build_sub_triangle(
    triangle: list[list[bool]], middles: list[int]
) -> list[list[bool]]:
    triangle_h = [triangle[i - 1] for i in middles]
    return [[row[m - 1] for m in middles[:i]] for i, row in enumerate(triangle_h, 1)]


def find_middle(triangle: list[list[bool]], indices: list[int]) -> list[list[int]]:
    corners, edges, middles = sort_vertices(triangle)
    ce_indices = [indices[m - 1] for m in (corners + edges)]
    middle_indices = [indices[m - 1] for m in middles]
    if len(middles) == 1:
        return [ce_indices, middle_indices]
    return [ce_indices] + find_middle(
        build_sub_triangle(triangle, middles), middle_indices
    )


def remap_instructions(
    instructions: list[tuple[int, list[int]]], index_map: dict[int, int]
) -> list[tuple[int, list[int]]]:
    return [
        (index_map[number], [index_map[i] for i in connections])
        for number, connections in instructions
    ]


def get_middles_connections(
    instructions: list[str],
) -> tuple[list[int], list[list[bool]], list[list[int]]]:
    prepped_instructions = prep_instructions(instructions)
    indices = get_indices(prepped_instructions)
    index_map = {indices[i]: i + 1 for i, _ in enumerate(indices)}
    remapped_instructions = remap_instructions(prepped_instructions, index_map)
    dim = len(indices)
    connection_triangle = fill_connection_triangle(
        build_triangle(dim), remapped_instructions
    )
    middle_history = find_middle(connection_triangle, [i + 1 for i in range(dim)])
    return indices, connection_triangle, middle_history


def part_1(instructions: list[str]) -> int:
    indices, _, middle_history = get_middles_connections(instructions)
    middle_remapped = middle_history[-1][0]
    return indices[middle_remapped - 1]


def connections_to(target: int, triangle: list[list[bool]]) -> list[int]:
    conn_h = [i + 1 for i, connection in enumerate(triangle[target - 1]) if connection]
    conn_v = [
        i for i, row in enumerate(triangle[target - 1 :], target) if row[target - 1]
    ]
    return conn_h + conn_v


def mutual_connections(n: int, m: int, triangle: list[list[bool]]) -> list[int]:
    n_connections = connections_to(n, triangle)
    m_connections = connections_to(m, triangle)
    return [i for i in n_connections if i in m_connections]


def are_connected(n: int, m: int, triangle: list[list[bool]]) -> bool:
    m_connections = connections_to(m, triangle)
    return n in m_connections


def build_matrix(dim: int, fill: Any = 0) -> list[list[int]]:
    return [[fill for _ in range(dim)] for _ in range(dim)]


def find_mutual_corner(
    e1: int, other_edges: list[int], inside_corner: int, triangle: list[list[bool]]
) -> tuple[int, int]:
    """
    returns the next corner and edge
    """
    for e2 in other_edges:
        m = mutual_connections(e1, e2, triangle)
        m.remove(inside_corner)
        if m:
            return m[0], e2
    return -1, -1


def add_first_layer(
    grid: list[list[int]],
    mid_index: int,
    triangle: list[list[bool]],
) -> list[list[int]]:
    centre = grid[mid_index][mid_index]
    edges = connections_to(centre, triangle)
    e = edges[0]
    grid[mid_index][mid_index - 1] = e  # left
    edges.remove(e)
    c, e = find_mutual_corner(e, edges, centre, triangle)
    edges.remove(e)
    grid[mid_index - 1][mid_index - 1] = c  # top left
    grid[mid_index - 1][mid_index] = e  # top
    c, e = find_mutual_corner(e, edges, centre, triangle)
    edges.remove(e)
    grid[mid_index - 1][mid_index + 1] = c  # top right
    grid[mid_index][mid_index + 1] = e  # right
    grid[mid_index + 1][mid_index] = edges[0]  # bottom
    c = mutual_connections(e, edges[0], triangle)
    c.remove(centre)
    grid[mid_index + 1][mid_index + 1] = c[0]  # bottom right
    c = mutual_connections(
        grid[mid_index][mid_index - 1], grid[mid_index + 1][mid_index], triangle
    )
    c.remove(centre)
    grid[mid_index + 1][mid_index - 1] = c[0]  # bottom right
    return grid


def add_central_edges(
    grid: list[list[int]],
    mid_index: int,
    border: list[int],
    triangle: list[list[bool]],
    radius: int,
) -> list[list[int]]:
    left = grid[mid_index][mid_index - (radius - 1)]
    adjacent = [b for b in border if are_connected(left, b, triangle)]
    assert len(adjacent) == 1
    grid[mid_index][mid_index - (radius)] = adjacent[0]

    top = grid[mid_index - (radius - 1)][mid_index]
    adjacent = [b for b in border if are_connected(top, b, triangle)]
    assert len(adjacent) == 1
    grid[mid_index - (radius)][mid_index] = adjacent[0]

    right = grid[mid_index][mid_index + (radius - 1)]
    adjacent = [b for b in border if are_connected(right, b, triangle)]
    assert len(adjacent) == 1
    grid[mid_index][mid_index + (radius)] = adjacent[0]

    bottom = grid[mid_index + (radius - 1)][mid_index]
    adjacent = [b for b in border if are_connected(bottom, b, triangle)]
    assert len(adjacent) == 1
    grid[mid_index + (radius)][mid_index] = adjacent[0]
    return grid


def print_grid(grid):
    print("============================================")
    for row in grid:
        print("|".join([f"{i}" if i else "" for i in row]))


def get_adjacents(row: int, col: int, grid: list[list[int]]) -> list[int]:
    directions = [[0, -1], [-1, 0], [0, 1], [1, 0]]
    adjacents = []
    dim = len(grid)
    for direction in directions:
        r = row + direction[0]
        c = col + direction[1]
        if r < 0 or c < 0 or r >= dim or c >= dim:
            continue
        candidate = grid[row + direction[0]][col + direction[1]]
        if candidate:
            adjacents.append(candidate)

    return adjacents


def number_in_grid(n: int, grid: list[list[int]]) -> bool:
    for row in grid:
        for cell in row:
            if cell == n:
                return True
    return False


def grid_not_full(grid: list[list[int]]) -> bool:
    for row in grid:
        for cell in row:
            if not cell:
                return True
    return False


def fill_grid(grid, triangle):
    for i, row in enumerate(grid):
        for j, cell in enumerate(row):
            if cell:
                continue
            adjacents = get_adjacents(i, j, grid)
            if len(adjacents) < 2:
                continue
            candidates = mutual_connections(adjacents[0], adjacents[1], triangle)
            for candidate in candidates:
                if number_in_grid(candidate, grid):
                    continue
                grid[i][j] = candidate
    return grid


def build_grid(
    triangle: list[list[bool]], edge_history: list[list[int]]
) -> list[list[int]]:
    side_len = int((len(edge_history[0]) - 4) / 4) + 2
    mid_index = int((side_len - 1) / 2)
    grid = build_matrix(side_len)
    centre = edge_history[-1][0]
    grid[mid_index][mid_index] = centre
    grid = add_first_layer(grid, mid_index, triangle)
    for i in range(1, mid_index):
        border = edge_history[-(i + 2)]
        grid = add_central_edges(grid, mid_index, border, triangle, i + 1)
    while grid_not_full(grid):
        fill_grid(grid, triangle)
    return grid


def part_2(instructions: list[str]):
    indices, triangle, middle_history = get_middles_connections(instructions)
    grid = build_grid(triangle, middle_history)
    grid = [[indices[i - 1] for i in row] for row in grid]
    one_target = [47, 30]
    two_target = [29, 59]
    three_target = [56, 35]
    for _ in range(1000):
        transformation = choice([h_reflect, v_reflect, rotate])
        grid = transformation(grid)
        one = get_coords(1, grid)
        if not one:
            raise AssertionError("1 not found in grid")
        two = get_coords(2, grid)
        if not two:
            raise AssertionError("2 not found in grid")
        three = get_coords(3, grid)
        if not three:
            raise AssertionError("3 not found in grid")
        offset = [one_target[0] - one[0], one_target[1] - one[1]]
        if [two[0] + offset[0], two[1] + offset[1]] != two_target:
            continue
        if [three[0] + offset[0], three[1] + offset[1]] != three_target:
            continue
        return [a + offset[i] for i, a in enumerate(get_coords(2026, grid))]


def h_reflect(grid: list[list[int]]) -> list[list[int]]:
    return grid[::-1]


def v_reflect(grid: list[list[int]]) -> list[list[int]]:
    return [row[::-1] for row in grid]


def rotate(grid: list[list[int]]) -> list[list[int]]:
    return [[row[i] for row in grid][::-1] for i, _ in enumerate(grid)]


def get_coords(n: int, grid: list[list[int]]) -> list[int] | None:
    for i, row in enumerate(grid):
        for j, cell in enumerate(row):
            if cell == n:
                return [i, j]
