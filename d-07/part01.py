from pathlib import Path

from fractions import Fraction

from collections import defaultdict


INPUT = Path(__file__).with_name("input.txt")


def pair(text):
    return list(map(Fraction, text.split(",")))


pivots = {}


for line in INPUT.read_text().splitlines():

    if not line.strip():
        continue

    name, text = line.split(" is ", 1)
    parts = text.split()

    coefficients = defaultdict(Fraction)
    coefficients[name] += 1

    if parts[0] == "at":

        rhs = pair(parts[1])

    elif parts[0] == "between":

        coefficients[parts[1]] -= Fraction(1, 2)
        coefficients[parts[3]] -= Fraction(1, 2)

        rhs = [Fraction(0), Fraction(0)]

    else:

        coefficients[parts[2]] -= 1
        rhs = pair(parts[0])

    coefficients = {
        k: v for k, v in coefficients.items()
        if v
    }

    while coefficients:

        key = min(coefficients)
        factor = coefficients[key]

        if key not in pivots:

            pivots[key] = (
                {
                    k: v / factor
                    for k, v in coefficients.items()
                },
                [v / factor for v in rhs]
            )

            break

        old, values = pivots[key]

        for k, v in old.items():

            coefficients[k] = (
                coefficients.get(k, 0) - factor * v
            )

            if not coefficients[k]:
                del coefficients[k]

        rhs = [
            a - factor * b
            for a, b in zip(rhs, values)
        ]

    else:

        if any(rhs):
            raise ValueError("Inconsistent equations")


def resolve(target):

    coefficients = {
        target: Fraction(1)
    }

    result = [Fraction(0), Fraction(0)]

    for key in sorted(pivots):

        factor = coefficients.pop(key, 0)

        if not factor:
            continue

        row, rhs = pivots[key]

        for k, v in row.items():

            if k != key:

                coefficients[k] = (
                    coefficients.get(k, 0) - factor * v
                )

                if not coefficients[k]:
                    del coefficients[k]

        result = [
            a + factor * b
            for a, b in zip(result, rhs)
        ]

    if coefficients:
        raise ValueError(
            f"Location {target} is not uniquely determined"
        )

    return result


x, y = resolve("SHOVEL")


print(f"Final Answer: {x},{y}")