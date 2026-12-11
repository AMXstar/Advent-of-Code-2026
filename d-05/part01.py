from pathlib import Path

import re


INPUT = Path(__file__).with_name("input.txt")


buttons = re.findall(
    r"\[([^\]]+)\]", INPUT.read_text()
)

if not buttons:
    raise ValueError("No buttons found in input.txt")


def press(value, button):

    if button == "oct":
        return int(format(value, "o"))

    if button == "bksp":
        return value // 10

    if button.startswith("*"):
        return value * int(button[1:])

    if button.startswith("/"):
        return value // int(button[1:])

    if "->" in button:
        a, b = button.split("->")
        return int(str(value).replace(a, b))

    return int(str(value) + button)


seen = {0}
frontier = {0}


for _ in range(3):

    frontier = {
        press(value, button)
        for value in frontier
        for button in buttons
    } - seen


    seen.update(frontier)


print("Final Answer:", sum(seen))