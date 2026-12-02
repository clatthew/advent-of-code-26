def step_dist(location: str, target: str, pattern: str = "roygbv") -> int:
    loc_in_pattern = pattern.index(location)
    upcoming = pattern[loc_in_pattern + 1 :] + pattern[: loc_in_pattern + 1]
    return upcoming.index(target) + 1


def part_1(instructions: str) -> int:
    distance = 0
    location = "r"
    for instruction in instructions:
        distance += step_dist(location, instruction)
        location = instruction
    return distance


def get_freqs(instructions: str) -> dict[str, int]:
    freqs = dict(zip("roygbv", [0] * 6))
    for instruction in instructions:
        freqs[instruction] += 1
    return freqs


def part_2(instructions: str) -> int:
    freqs = get_freqs(instructions)
    dist = 0
    order = "rvbgyo"
    last_colour = order[0]
    for colour in order:
        if freqs[colour] == 0:
            continue
        dist += step_dist(last_colour, colour)
        dist += 6 * (freqs[colour] - 1)
        last_colour = colour
    return dist
