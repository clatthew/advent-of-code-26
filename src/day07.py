def part_1(information: list[str], target: str = "SHOVEL") -> tuple[int, int]:
    for _ in range(50):
        is_froms = [i for i in information if " from " in i]
        f_synonyms = find_from_synonyms(is_froms)
        information = remove_synonyms(information, f_synonyms)
        betweens = [i for i in information if " between " in i]
        b_synonyms = find_between_synonyms(betweens)
        information = remove_synonyms(information, b_synonyms)
    information = remove_dupes(information)
    with open("ins.txt", "w") as f:
        f.writelines("\n".join(information))
    is_ats = [i for i in information if " is at " in i]
    known_locations = apply_is_ats([i.split(" ") for i in is_ats], {})
    other_infos = [i for i in information if i not in is_ats]
    other_infos_list = [i.split(" ") for i in other_infos]
    current_infos_len = len(other_infos_list)
    chances = 3
    while target not in known_locations:
        known_locations, other_infos_list = apply_information(
            other_infos_list, known_locations
        )
        if len(other_infos_list) == current_infos_len:
            chances -= 1
            if chances == 0:
                with open("output.txt", "w") as f:
                    f.writelines("\n".join([" ".join(i) for i in other_infos_list]))
                return
        current_infos_len = len(other_infos_list)
    return known_locations[target]


def reverse_coords(coords: str) -> str:
    coords_list = [int(i) for i in coords.split(",")]
    return f"{-coords_list[0]},{-coords_list[1]}"


def from_between(information: list[str]) -> list[str]:
    froms = [i for i in information if " from " in i]
    froms_lists = [i.split(" ") for i in froms]
    from_ids = [",".join(sorted([i[0], i[-1]])) for i in froms_lists]
    betweens = [i for i in information if " is between " in i]
    betweens_lists = [i.split(" ") for i in betweens]
    commons = []
    for b in betweens_lists:
        bs = [b[0], b[-3], b[-1]]
        keys = [
            ",".join(sorted([bs[0], bs[1]])),
            ",".join(sorted([bs[0], bs[2]])),
            ",".join(sorted([bs[1], bs[2]])),
        ]
        commons += [i for i in keys if i in from_ids]
    return commons


def reverse_from(is_from: list[str]):
    a = is_from[0]
    b = is_from[-1]
    coords = is_from[-3]
    return [b, "is", reverse_coords(coords), "from", a]


def reverse_between(between: list[str]) -> str:
    return " ".join([between[0], "is between", between[-1], "and", between[-3]])


def remove_dupes(information: list[str]) -> list[str]:
    output = []
    for info in information:
        if info in output:
            continue
        if " is at " in info:
            output.append(info)
            continue
        info_list = info.split(" ")
        if " from " in info:
            info = info.replace("+", "")
            if reverse_from(info_list) in output:
                continue
        elif " is between " in info and reverse_between(info_list) in output:
            continue
        output.append(info)
    return output


def remove_synonyms(
    information: list[str], synonyms: dict[str, list[str]]
) -> list[str]:
    is_froms_string = "|" + "|".join(information) + "|"
    for key, val in synonyms.items():
        for v in val:
            is_froms_string = is_froms_string.replace(f"|{v} ", f"|{key} ")
            is_froms_string = is_froms_string.replace(f" {v}|", f" {key}|")
            is_froms_string = is_froms_string.replace(f" {v} ", f" {key} ")
    is_froms_2 = is_froms_string.split("|")
    unique_instructions = []
    for i in is_froms_2:
        if i and i not in unique_instructions:
            unique_instructions.append(i)
    return unique_instructions


def add_to_dict(dict, key, val):
    if key not in dict:
        dict[key] = [val]
    else:
        dict[key].append(val)
    return dict


def find_between_synonyms(is_betweens: list[str]) -> dict[str, list[str]]:
    is_btw_lists = [i.split(" ") for i in is_betweens]
    seen_1 = {}  # 1st and 3rd match
    seen_2 = {}  # 1st and second match
    seen_3 = {}  # 2nd and third match
    for i in is_btw_lists:
        ingredients = [i[0], i[-3], i[-1]]
        # type 1
        key = ingredients[0] + "," + ingredients[2]
        seen_1 = add_to_dict(seen_1, key, ingredients[1])
        # type 2
        key = ",".join(ingredients[:2])
        seen_2 = add_to_dict(seen_2, key, ingredients[2])
        # type 3
        key = ",".join(sorted(ingredients[1:]))
        seen_3 = add_to_dict(seen_3, key, ingredients[0])
    synonyms_1 = {i[0]: i[1:] for _, i in seen_1.items() if len(i) > 1}
    synonyms_2 = {i[0]: i[1:] for _, i in seen_2.items() if len(i) > 1}
    synonyms_3 = {i[0]: i[1:] for _, i in seen_3.items() if len(i) > 1}
    return synonyms_1 | synonyms_2 | synonyms_3


def find_from_synonyms(is_froms: list[str]) -> dict[str, list[str]]:
    is_froms = [i.replace("+", "") for i in is_froms]
    is_froms_lists = [i.split(" ") for i in is_froms]
    reversed_is_froms = [reverse_from(i) for i in is_froms_lists]
    seen_is_froms = {}
    synonyms = {}
    for i in is_froms_lists + reversed_is_froms:
        has_synonym = False
        for key, val in seen_is_froms.items():
            if val == i[1:]:
                has_synonym = True
                if key in synonyms:
                    synonyms[key].append(i[0])
                else:
                    synonyms[key] = [i[0]]
        if not has_synonym:
            seen_is_froms[i[0]] = i[1:]
    return synonyms


def apply_information(
    information: list[list[str]], known_locations: dict[str, tuple[int, int]]
) -> tuple[dict[str, tuple[int, int]], list[list[str]]]:
    unused_infos = []
    for info in information:
        ingredients = [info[0], info[-1]]
        if "from" in info:
            knowns = knowns_in(ingredients, known_locations)
            if knowns == 0:
                unused_infos.append(info)
                continue
            elif knowns == 2:
                continue
            known_locations = apply_from(info, known_locations)
        elif "between" in info:
            ingredients.append(info[-3])
            knowns = knowns_in(ingredients, known_locations)
            if knowns == 3:
                continue
            if knowns < 2:
                unused_infos.append(info)
                continue
            known_locations = apply_is_between(info, known_locations)
        else:
            raise AssertionError(f"instruction not understood: {info}")
    return known_locations, unused_infos


def apply_is_between(
    info: list[str], known_locations: dict[str, tuple[int, int]]
) -> dict[str, tuple[int, int]]:
    b = [info[0], info[-3], info[-1]]
    assert knowns_in(b, known_locations) == 2
    if b[0] not in known_locations:
        known_locations[b[0]] = (
            int(0.5 * (known_locations[b[1]][0] + known_locations[b[2]][0])),
            int(0.5 * (known_locations[b[1]][1] + known_locations[b[2]][1])),
        )
    else:
        if b[1] in known_locations:
            k = b[1]
            u = b[2]
        else:
            k = b[2]
            u = b[1]
        known_locations[u] = (
            2 * known_locations[b[0]][0] - known_locations[k][0],
            2 * known_locations[b[0]][1] - known_locations[k][1],
        )
    return known_locations


def apply_from(
    info: list[str], known_locations: dict[str, tuple[int, int]]
) -> dict[str, tuple[int, int]]:

    coords = [int(i) for i in info[2].split(",")]
    a = info[0]
    b = info[-1]
    assert knowns_in([a, b], known_locations) == 1
    if b in known_locations:
        known_locations[a] = (
            known_locations[b][0] + coords[0],
            known_locations[b][1] + coords[1],
        )
    else:
        known_locations[b] = (
            known_locations[a][0] - coords[0],
            known_locations[a][1] - coords[1],
        )
    return known_locations


def apply_is_at(
    info: list[str], known_locations: dict[str, tuple[int, int]]
) -> dict[str, tuple[int, int]]:
    coords = [int(i) for i in info[-1].split(",")]
    known_locations[info[0]] = (coords[0], coords[1])
    return known_locations


def apply_is_ats(
    information: list[list[str]], known_locations: dict[str, tuple[int, int]]
) -> dict[str, tuple[int, int]]:
    for info in information:
        known_locations = apply_is_at(info, known_locations)
    return known_locations


def knowns_in(points: list[str], known_locations: dict[str, tuple[int, int]]) -> int:
    return sum([p in known_locations for p in points])


def information_containing(
    target: str, information: list[list[str]]
) -> list[list[str]]:
    infos = [i for i in information if i[0] == target]
    infos += [i for i in information if i[-1] == target]
    infos += [i for i in information if i[-3] == target and "between" in i]
    return infos


def use_info(
    target: str,
    info: list[str],
    known_locations: dict[str, tuple[int, int]],
    information: list[list[str]],
) -> dict[str, tuple[int, int]]:
    if target in known_locations:
        return known_locations
    ingredients = [info[0], info[-1]]
    if "from" in info:
        known = [i in known_locations for i in ingredients]
        no_known = sum(known)

        if no_known == 0:
            t_index = ingredients.index(target)
            known_locations = find_target(
                ingredients[1 - t_index], information, known_locations
            )
        known_locations = apply_from(info, known_locations)

    elif "between" in info:
        ingredients.append(info[-3])
        known = [i in known_locations for i in ingredients]
        others = [i for i in ingredients if i != target and i not in known_locations]
        for o in others:
            known_locations = find_target(o, information, known_locations)
        known_locations = apply_is_between(info, known_locations)
    return known_locations


def find_target(
    target: str,
    information: list[list[str]],
    known_locations: dict[str, tuple[int, int]],
) -> dict[str, tuple[int, int]]:
    if target in known_locations:
        return known_locations
    t_infos = information_containing(target, information)
    for info in t_infos:
        known_locations = use_info(target, info, known_locations, information)
    return known_locations
