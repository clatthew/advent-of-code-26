def add_blocker_frame(mainboard: list[str]):
    h_dim = len(mainboard[0]) + 2
    new_mainboard = [f"#{row}#" for row in mainboard]
    return ["#" * h_dim] + new_mainboard + ["#" * h_dim]


def remove_blocker_frame(mainboard: list[str]):
    return [row[1:-1] for row in mainboard[1:-1]]


def get_position_factor(row: int, col: int) -> int:
    return 1 + row + 1000 * col


def get_print_time(mainboard: list[str]) -> int:
    time = 0
    symbol_times = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13, "#": 0, ".": 0}
    for i, row in enumerate(mainboard):
        for j, symbol in enumerate(row):
            time += symbol_times[symbol] * get_position_factor(i, j)
    return time


def get_neighbours(
    mainboard: list[str], row: int, col: int
) -> tuple[str, str, str, str]:
    """
    returns the content of the cell above, right, down, left
    """
    area = [i[col - 1 : col + 2] for i in mainboard[row - 1 : row + 2]]
    return area[0][1], area[1][2], area[2][1], area[1][0]


def add_trace(mainboard: list[str], row: int, col: int) -> str | None:
    up, right, down, left = get_neighbours(mainboard, row, col)
    up_blocked = up in ["#", "-", "L", "J"]
    down_blocked = down in ["#", "-", "7", "F"]
    left_blocked = left in ["#", "|", "7", "J"]
    right_blocked = right in ["#", "|", "L", "F"]
    no_blocks = sum([up_blocked, down_blocked, left_blocked, right_blocked])
    if no_blocks == 2:
        if (1 - up_blocked) * (1 - down_blocked):
            return "|"
        if (1 - left_blocked) * (1 - right_blocked):
            return "-"
        if (1 - left_blocked) * (1 - up_blocked):
            return "J"
        if (1 - left_blocked) * (1 - down_blocked):
            return "7"
        if (1 - right_blocked) * (1 - up_blocked):
            return "L"
        if (1 - right_blocked) * (1 - down_blocked):
            return "F"
    up_connected = up in ["7", "F", "|"]
    down_connected = down in ["L", "J", "|"]
    left_connected = left in ["-", "F", "L"]
    right_connected = right in ["-", "J", "7"]
    no_connections = sum(
        [up_connected, down_connected, left_connected, right_connected]
    )
    if no_connections != 2:
        return None
    if up_connected * down_connected:
        return "|"
    if up_connected * left_connected:
        return "J"
    if up_connected * right_connected:
        return "L"
    if left_connected * right_connected:
        return "-"
    if left_connected * down_connected:
        return "7"
    if right_connected * down_connected:
        return "F"


def make_fix(mainboard: list[str]) -> tuple[list[str], bool]:
    for i, row in enumerate(mainboard[1:-1], 1):
        for j, col in enumerate(row[1:-1], 1):
            if col != ".":
                continue
            new_trace = add_trace(mainboard, i, j)
            if new_trace is None:
                continue
            mainboard[i] = f"{row[:j]}{new_trace}{row[j + 1 :]}"
            return mainboard, True
    return mainboard, False


def fix_mainboard(mainboard: list[str]) -> list[str]:
    # mainboard = add_blocker_frame(mainboard)
    changed = True
    while changed:
        mainboard, changed = make_fix(mainboard)
    return mainboard


def part_1(mainboard: list[str]) -> int:
    mainboard = add_blocker_frame(mainboard)
    return get_print_time(remove_blocker_frame(fix_mainboard(mainboard)))


def get_connections(
    up: str, right: str, down: str, left: str
) -> tuple[bool, bool, bool, bool]:
    return (
        up in ["7", "F", "|"],
        right in ["-", "J", "7"],
        down in ["L", "J", "|"],
        left in ["-", "F", "L"],
    )


def get_openings(
    up: str, right: str, down: str, left: str
) -> tuple[bool, bool, bool, bool]:
    return (
        up not in ["L", "J", "#", "-"],
        right not in ["|", "#", "F", "L"],
        down not in ["7", "F", "#", "-"],
        left not in ["|", "7", "J", "#"],
    )


def make_connection(
    up: str | None = None,
    right: str | None = None,
    down: str | None = None,
    left: str | None = None,
) -> str | None:
    assert sum([i is None for i in [up, down, right, left]]) == 2


def get_candidates(mainboard: list[str], row: int, col: int) -> list[str]:
    up, right, down, left = get_neighbours(mainboard, row, col)
    uc, rc, dc, lc = get_connections(up, right, down, left)
    no_connections = uc + dc + lc + rc
    if no_connections > 2:
        return []
    if no_connections == 2:
        if uc and rc:
            return ["L"]
        if uc and lc:
            return ["J"]
        if uc and dc:
            return ["|"]
        if lc and dc:
            return ["7"]
        if rc and dc:
            return ["F"]
        if lc and rc:
            return ["-"]
    uo, ro, do, lo = get_openings(up, right, down, left)
    candidates = []
    if no_connections == 0:
        if uo and do:
            candidates.append("|")
        if uo and lo:
            candidates.append("J")
        if uo and ro:
            candidates.append("L")
        if lo and ro:
            candidates.append("-")
        if lo and do:
            candidates.append("7")
        if do and ro:
            candidates.append("F")
        return candidates
    if uc:
        if ro:
            candidates.append("L")
        if lo:
            candidates.append("J")
        if do:
            candidates.append("|")
    elif lc:
        if ro:
            candidates.append("-")
        if uo:
            candidates.append("J")
        if do:
            candidates.append("7")
    elif rc:
        if uo:
            candidates.append("L")
        if lo:
            candidates.append("-")
        if do:
            candidates.append("F")
    elif dc:
        if uo:
            candidates.append("|")
        if lo:
            candidates.append("7")
        if ro:
            candidates.append("F")
    return candidates


def get_next_pos(
    mainboard: list[str], c_pos: tuple[int, int], l_pos: tuple[int, int] | None = None
) -> tuple[int, int] | None:
    symbol = mainboard[c_pos[0]][c_pos[1]]
    if l_pos is None:
        if symbol == "|":
            return c_pos[0] + 1, c_pos[1]
        if symbol == "-":
            return c_pos[0], c_pos[1] + 1
        if symbol == "L":
            return c_pos[0], c_pos[1] + 1
        if symbol == "F":
            return c_pos[0], c_pos[1] + 1
        if symbol == "J":
            return c_pos[0] - 1, c_pos[1]
        if symbol == "7":
            return c_pos[0] + 1, c_pos[1]
        return None
    if symbol == "|":
        if l_pos[0] > c_pos[0]:
            return c_pos[0] - 1, c_pos[1]
        return c_pos[0] + 1, c_pos[1]
    if symbol == "-":
        if l_pos[1] > c_pos[1]:
            return c_pos[0], c_pos[1] - 1
        return c_pos[0], c_pos[1] + 1
    if symbol == "L":
        if l_pos[1] > c_pos[1]:
            return c_pos[0] - 1, c_pos[1]
        return c_pos[0], c_pos[1] + 1
    if symbol == "F":
        if l_pos[0] > c_pos[0]:
            return c_pos[0], c_pos[1] + 1
        return c_pos[0] + 1, c_pos[1]
    if symbol == "J":
        if l_pos[1] < c_pos[1]:
            return c_pos[0] - 1, c_pos[1]
        return c_pos[0], c_pos[1] - 1
    if symbol == "7":
        if l_pos[0] > c_pos[0]:
            return c_pos[0], c_pos[1] - 1
        return c_pos[0] + 1, c_pos[1]


def len_circuit_from(
    mainboard: list[str],
    start_pos: tuple[int, int],
    max_len: int,
    checkeds: list[list[int]],
) -> tuple[int | None, list[list[int]]]:
    last_pos = start_pos
    current_pos = get_next_pos(mainboard, last_pos)
    if current_pos is None:
        return None, checkeds
    for d in range(2, max_len):
        checkeds[current_pos[0]][current_pos[1]] = 1
        next_pos = get_next_pos(mainboard, current_pos, last_pos)
        if next_pos is None:
            return None, checkeds
        if next_pos == start_pos:
            return d, checkeds
        last_pos = current_pos
        current_pos = next_pos
    return None, checkeds


def sub_loop_in_mainboard_2(mainboard: list[str]) -> bool:
    mainboard_string = "".join(mainboard)
    max_circuit_len = len(mainboard_string.replace("#", ""))
    checkeds = [[0 for _ in mainboard[0]] for _ in mainboard]
    for i, row in enumerate(mainboard):
        for j, cell in enumerate(row):
            if checkeds[i][j]:
                continue
            if cell in ["#", "."]:
                continue
            circuit_len, checkeds = len_circuit_from(
                mainboard, (i, j), max_circuit_len, checkeds
            )
            if circuit_len is None:
                continue
            if circuit_len < max_circuit_len:
                return True
    return False


def fill_mainboard(mainboard: list[str]) -> list[str] | None:
    mainboard_str = "".join(mainboard)
    if sub_loop_in_mainboard_2(mainboard):
        return None
    if "." not in mainboard_str:
        return mainboard
    for i, row in enumerate(mainboard[1:-1], 1):
        for j, cell in enumerate(row[1:-1], 1):
            if cell != ".":
                continue
            candidates = get_candidates(mainboard, i, j)
            if len(candidates) == 0:
                return None
            for c in candidates:
                next_step = fill_mainboard(
                    fix_mainboard(
                        mainboard[:i]
                        + [f"{row[:j]}{c}{row[j + 1 :]}"]
                        + mainboard[i + 1 :]
                    ),
                )
                if next_step:
                    return next_step
            return None


def part_2(mainboard: list[str]) -> int | None:
    filled_mainboard = fill_mainboard(add_blocker_frame(mainboard))
    if filled_mainboard:
        return get_print_time(remove_blocker_frame(filled_mainboard))
