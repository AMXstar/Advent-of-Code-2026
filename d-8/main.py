
from math import isqrt

data = {}

with open("input.txt", "r") as file:
    for line in file:
        if line.strip():
            key, value = line.strip().split(":")
            data[key.strip()] = value.strip()

seed = data["Seed"]
start = int(data["Password start"]) + 100_000_000_000_000
length = int(data["Password length"])


def get_char(index):

    while index >= len(seed):

        k = index - len(seed)

        n = (isqrt(8 * k + 1) + 1) // 2

        offset = k - n * (n - 1) // 2

        index = 2 * n - 2 - offset

    return seed[index]


password = ""

for i in range(start - 1, start - 1 + length):
    password += get_char(i)

print("Final Answer:", password)
