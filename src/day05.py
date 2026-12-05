from math import log


def p_ary(n: int, p: int = 8) -> int:
    if n == 0:
        return 0
    rep = ""
    for i in range(int(log(n, p)), -1, -1):
        quotient = n // (p**i)
        n = n - quotient * p**i
        rep += f"{quotient}"
    return int(rep)


def key_oct(display: str) -> str:
    return f"{p_ary(int(display))}"


def key_bksp(display: str) -> str:
    if len(display) <= 1:
        return f"{0}"
    return display[:-1]


def key_A(display: str, A: int) -> str:
    if display == "0":
        return f"{A}"
    return display + f"{A}"


def key_multA(display: str, A: int) -> str:
    return f"{int(display) * A}"


def key_divA(display: str, A: int) -> str:
    return f"{int(int(display) / A)}"


def key_substitute(display: str, A: int, B: int) -> str:
    return display.replace(f"{A}", f"{B}")


def push_buttons(button_seq: list[str]) -> int:
    display = "0"
    for button in button_seq:
        display = push_button(button, display)
    return int(display)


def push_button(button: str, display: str) -> str:
    current_state = display
    if button == "":
        return display
    elif button == "bksp":
        display = key_bksp(display)
    elif button == "oct":
        display = key_oct(display)
    elif button[0] == "*":
        display = key_multA(display, int(button[1]))
    elif button[0] == "/":
        display = key_divA(display, int(button[1]))
    elif "->" in button:
        numbers = [int(i) for i in button.split("->")]
        display = key_substitute(display, numbers[0], numbers[1])
    else:
        display = key_A(display, int(button))
    if len(display) > 4:
        return current_state
    return display


def sort_buttons(buttons: list[str]) -> tuple[list[str], list[str]]:
    numbers = []
    operations = [""]
    for button in buttons:
        if button.isdigit():
            numbers.append(button)
        else:
            operations.append(button)
    return numbers, operations


def find_button_seqs(numbers: list[str], operations: list[str]) -> list[list[str]]:
    options = []
    for first_press in numbers + operations:
        for second_press in numbers + operations:
            for third_press in numbers + operations:
                options.append([first_press, second_press, third_press])
    return options


def find_every_number(numbers: list[str], operations: list[str]) -> list[int]:
    found_numbers = []
    for seq in find_button_seqs(numbers, operations):
        result = push_buttons(seq)
        if result in found_numbers:
            continue
        found_numbers.append(result)
    return found_numbers


def part_1(buttons: list[str]) -> int:
    return sum(find_every_number(*sort_buttons(buttons)))


def investigate_number(number: int, buttons: list[str]) -> list[int]:
    return [int(push_button(button, f"{number}")) for button in buttons]


def find_every_number_2(
    numbers: list[int], buttons: list[str], found_numbers: list[int]
) -> list[int]:
    new_finds = []
    for number in numbers:
        new_finds += [
            i
            for i in investigate_number(number, buttons)
            if i not in found_numbers + new_finds
        ]
    if not new_finds:
        return list(set(found_numbers))  # shouldn't need this dirty trick
    return find_every_number_2(new_finds, buttons, found_numbers + new_finds)


def part_2(buttons: list[str]) -> int:
    return sum(find_every_number_2([0], buttons, [0]))
