from pathlib import Path


INPUT = Path(__file__).with_name("input.txt")


def minimum_instructions(barcode):

    known = [
        (i, ch)
        for i, ch in enumerate(barcode)
        if ch != "?"
    ]

    if not known:
        return 1

    for size in range(1, len(barcode) + 1):

        pattern = {}

        for i, ch in known:

            slot = i % size

            if slot in pattern and pattern[slot] != ch:
                break

            pattern[slot] = ch

        else:
            return size


barcodes = INPUT.read_text().split()


total = sum(map(minimum_instructions, barcodes))


print("Final Answer:", total)