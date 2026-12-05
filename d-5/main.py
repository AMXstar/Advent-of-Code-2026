
with open("input.txt", "r") as file:
    buttons = file.read()

buttons = buttons.replace("[", " ").replace("]", " ").split()


def press(number, button):

    if button == "oct":
        return int(format(number, "o"))

    elif button == "bksp":
        return number // 10

    elif button.startswith("*"):
        return number * int(button[1:])

    elif button.startswith("/"):
        return number // int(button[1:])

    elif "->" in button:
        old, new = button.split("->")
        return int(str(number).replace(old, new))

    else:
        return int(str(number) + button)


reachable = {0}
current = {0}

while current:
    next_numbers = set()

    for number in current:
        for button in buttons:
            result = press(number, button)

            if result > 9999:
                continue

            if result not in reachable:
                next_numbers.add(result)
                reachable.add(result)

    current = next_numbers



print("Final Answer:", sum(reachable))

