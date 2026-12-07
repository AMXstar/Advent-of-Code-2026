from fractions import Fraction

rules = {}
known = {}

with open("input.txt", "r") as file:
    for line in file:
        if line.strip():
            name, rule = line.strip().split(" is ")
            rules[name] = rule.split()


def pair(text):
    return tuple(map(Fraction, text.split(",")))


changed = True

while changed:
    changed = False

    for name, rule in rules.items():
        if name in known:
            continue

        if rule[0] == "at":
            known[name] = pair(rule[1])

        elif rule[0] == "between":
            a, b = rule[1], rule[3]

            if a not in known or b not in known:
                continue

            x1, y1 = known[a]
            x2, y2 = known[b]

            known[name] = (
                (x1 + x2) / 2,
                (y1 + y2) / 2
            )

        else:
            ref = rule[2]

            if ref not in known:
                continue

            x, y = known[ref]
            dx, dy = pair(rule[0])

            known[name] = (x + dx, y + dy)

        changed = True

print("Known locations:", len(known))

import matplotlib.pyplot as plt

xs = [float(p[0]) for p in known.values()]
ys = [float(p[1]) for p in known.values()]


plt.scatter(xs, ys, s=5)

plt.axis("equal")

plt.grid()

plt.show()