from pathlib import Path


INPUT = Path(__file__).with_name("input.txt")


acc = 2026


for line in INPUT.read_text().splitlines():

    parts = line.split()

    if not parts:
        continue

    if len(parts) > 5:

        operator = parts[7]
        limit = int(parts[8])

        if operator == "<" and acc >= limit:
            continue

        if operator == ">" and acc <= limit:
            continue

    if parts[2] == "acc":

        acc += int(parts[4])

    else:

        acc = int(parts[2]) - acc


print("Final Answer:", acc)