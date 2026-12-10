from copy import copy

directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]


def distance_to_shelter(
    region: list[str], c_pos: tuple[int, int], l_pos: tuple[int, int]
) -> int | None:
    if region[c_pos[0]][c_pos[1]] == "S":
        return 0
    options = [(c_pos[0] + d[0], c_pos[1] + d[1]) for d in directions]
    options = [o for o in options if region[o[0]][o[1]] != "#" and o != l_pos]
    o_dists = []
    for option in options:
        o_dist = distance_to_shelter(region, option, c_pos)
        if o_dist is None:
            continue
        o_dists.append(1 + o_dist)
    if o_dists:
        return min(o_dists)
    return None


def get_robot_locations(region: list[str]) -> list[tuple[int, int]]:
    locations = []
    for i, row in enumerate(region):
        for j, cell in enumerate(row):
            if cell != "@":
                continue
            locations.append((i, j))
    return locations


def part_1(regions: list[list[str]]) -> int:
    output = 1
    for region in regions:
        locations = get_robot_locations(region)
        output *= sum([distance_to_shelter(region, i, i) for i in locations])
    return output


def print_region(region):
    print("\n".join(region))


def distance_to_shelter_bm(
    region: list[str],
    r_pos: list[tuple[int, int]],
    r_pos_history: list[list[tuple[int, int]]],
    # last_r_pos: list[tuple[int, int]],
    depth: int = 0,
    max_depth: int = 100,
) -> int | None:
    # print(r_pos)
    # print(all(region[r[0]][r[1]] == "S" for r in r_pos))
    r_pos_history.append(r_pos)
    if all(region[r[0]][r[1]] == "S" for r in r_pos):
        return 0
    if depth > max_depth:
        return None
    d_dists = []
    for d in directions:
        print(r_pos, d)
        candidate_r_pos = [(r[0] + d[0], r[1] + d[1]) for r in r_pos]
        next_r_pos = []
        for r, s in zip(r_pos, candidate_r_pos):
            if region[s[0]][s[1]] == "#":
                next_r_pos.append(r)
            else:
                next_r_pos.append(s)
        # if next_r_pos in [r_pos, last_r_pos]:
        #     continue
        if next_r_pos in r_pos_history:
            continue
        d_dist = distance_to_shelter_bm(
            region, next_r_pos, copy(r_pos_history), depth + 1
        )
        if d_dist is not None:
            d_dists.append(1 + d_dist)
    print(d_dists)
    if d_dists:
        return min(d_dists)
    return None
