def add_to_password(password: str, n: int) -> str:
    addition = password[:n][::-1]
    return password + addition


def part_1(seed: str, start: int, length: int, offset: int = 0) -> str:
    password = seed
    n = 1
    while len(password) + n < start + length + offset:
        password = add_to_password(password, n)
        password = password[1:]
        n += 1
    print(",".join(list(password)))
    return password[start - n + offset : start + length - n + offset]


def part_2(seed: str, start: int, length: int, offset: int = 0):
    pass
