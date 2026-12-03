with open("input.txt", "r") as file:
    program = file.read().strip()

print(program)


colors = "roygbv"
current = 0
distance = 0


for color in program:
    target = colors.index(color)
    step = (target - current) % 6

    if step == 0:
        step = 6
    
    distance += step
    current = target

print("final Answer:", distance)


