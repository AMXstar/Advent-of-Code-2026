with open("input.txt", "r") as file:
    barcodes = file.read().strip().splitlines()


def minimum_instructions(barcode):
    for size in range(1, len(barcode) + 1):
        pattern = {}
        valid = True

        for index, color in enumerate(barcode):
            if color == "?":
                continue

            position = index % size

            if position in pattern and pattern[position] != color:
                valid = False
                break

            pattern[position] = color

        if valid:
            return size


total = 0

for barcode in barcodes:
    total += minimum_instructions(barcode)

print("Final Answer:", total)