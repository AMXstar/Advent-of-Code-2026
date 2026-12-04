with open("input.txt", "r") as file:
    program = file.read().strip()

print(program)


colors = "roygbv"
current = 0
distance = 0



frequency = {}

for color in program:
    if color in frequency:
        frequency[color] += 1
    else:
        frequency[color] = 1

for i in range(len(program)):
    best_step = 0
    best_color = None

    for color in frequency:
        if frequency[color] > 0:
            target = colors.index(color)
            step = (target - current) % 6

            if step == 0:
                step = 6

            if step > best_step:
                best_step = step
                best_color = color

    distance += best_step
    current = colors.index(best_color)
    frequency[best_color] -= 1

print("final Answer:", distance)


