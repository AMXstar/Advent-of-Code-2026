from pathlib import Path


INPUT = Path(__file__).with_name("input.txt")

colors = "roygbv"

program = INPUT.read_text().strip()

current = 0

distance = 0


for color in program:

    target = colors.index(color)

    step = (target - current) % 6 or 6

    distance += step

    current = target


print("Final Answer:", distance)