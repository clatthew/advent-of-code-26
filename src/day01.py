def get_input(filepath: str) -> list[str]:
    with open(filepath, "r") as f:
        return [line.strip("\n") for line in f]


def ids_to_int(ids: list[str]) -> list[int]:
    return [int(i) for i in ids]


def return_top_3_product(ids: list[int]) -> int:
    zeroes = [0] * (max(ids) + 1)
    for id in ids:
        zeroes[id] += 1
    prod = 1
    biggest = 0
    for _ in range(3):
        biggest = zeroes.index(max(zeroes))
        prod *= biggest
        zeroes[biggest] = 0
    return prod


def get_counts(ids: list[int]) -> list[int]:
    counts = [0] * (max(ids))
    for id in ids:
        counts[id - 1] += 1
    return counts


def get_top_product(counts: list[int], n: int = 3) -> int:
    prod = 1
    biggest = 0
    for _ in range(n):
        biggest = counts.index(max(counts))
        prod *= biggest + 1
        counts[biggest] = 0
    return prod


def part_1(ids: list[int]) -> int:
    return get_top_product(get_counts(ids))


def part_2(ids: list[int]) -> int:
    counts = get_counts(ids)
    counts_max = max(counts)
    counts = [i if i else counts_max for i in counts]
    counts = [counts_max + 1 - i for i in counts]
    return get_top_product(counts)
