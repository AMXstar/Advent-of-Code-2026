
from collections import defaultdict
from math import inf

with open("input.txt", "r") as file:
    instructions = file.read().splitlines()

intervals = [(-inf, inf, 1)]

for line in instructions:

    parts = line.split()

    if not parts:
        continue

    addition = parts[2] == "acc"

    if addition:
        x = int(parts[4])
    else:
        x = int(parts[2])

    changes = defaultdict(int)

    def emit(a, b, count, apply):

        if a >= b:
            return

        if apply:

            if addition:
                a, b = a + x, b + x

            else:
                a, b = x - b + 1, x - a + 1

        changes[a] += count
        changes[b] -= count

    for a, b, count in intervals:

        if len(parts) == 5:
            emit(a, b, count, True)

        else:
            limit = int(parts[8])

            if parts[7] == "<":

                emit(a, min(b, limit), count, True)
                emit(max(a, limit), b, count, False)

            else:
                limit += 1

                emit(a, min(b, limit), count, False)
                emit(max(a, limit), b, count, True)

    intervals = []
    count = 0
    previous = -inf

    for point, delta in sorted(changes.items()):

        if not delta:
            continue

        if previous < point and count:
            intervals.append((previous, point, count))

        count += delta
        previous = point

answer = 0

for a, b, count in intervals:

    if a <= 2026 < b:
        answer = count
        break

print("Final Answer:", answer)
