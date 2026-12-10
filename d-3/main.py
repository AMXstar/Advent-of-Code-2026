from itertools import combinations

with open("input.txt", "r") as file:
    grid = file.read().strip().splitlines()



trees = []

for row in range(len(grid)):
    for col in range(len(grid[row])):
        if grid[row][col] == "#":
            trees.append((row, col))

tree_set = set(trees)
count = 0



for (r1, c1), (r2, c2) in combinations(trees, 2):

    dr = r2 - r1
    dc = c2 - c1

    if dc <= 0:
        continue

    C = (r1 + dc, c1 - dr)
    D = (r2 + dc, c2 - dr)

    if C in tree_set and D in tree_set:
        count += 1



print("Final Answer:", count)
