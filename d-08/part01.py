from pathlib import Path

from math import isqrt


INPUT = Path(__file__).with_name("input.txt")

data = {}


for line in INPUT.read_text().splitlines():

    if line.strip():

        key, value = line.split(":", 1)
        data[key.strip()] = value.strip()


seed = data["Seed"]

start = int(data["Password start"])

length = int(data["Password length"])


def get_char(index):

    while index >= len(seed):

        k = index - len(seed)

        n = (isqrt(8 * k + 1) + 1) // 2

        offset = k - n * (n - 1) // 2

        index = 2 * n - 2 - offset

    return seed[index]


password = "".join(
    get_char(i)
    for i in range(start - 1, start - 1 + length)
)


print("Final Answer:", password)