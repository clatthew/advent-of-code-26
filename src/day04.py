def find_barcode_period(barcode: str) -> int:
    b_len = len(barcode)
    for i in range(1, b_len):
        if try_period(barcode, i):
            return i
    return b_len


def try_period(barcode: str, period: int) -> bool:
    b_len = len(barcode)
    for offset in range(period):
        indices = [offset + i * period for i in range(int(b_len / period + 1))]
        candidates = [barcode[i] for i in indices if i < b_len]
        colour = candidates[0]
        for candidate in candidates[1:]:
            if candidate == "?":
                continue
            if colour == "?":
                colour = candidate
            elif colour != candidate:
                return False
    return True


def part_1(barcodes):
    return sum([find_barcode_period(barcode) for barcode in barcodes])


def part_2(barcodes):
    barcode = "".join(barcodes)
    return find_barcode_period(barcode)
