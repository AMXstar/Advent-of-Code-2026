with open("input.txt", "r") as file:
    grid = file.read().strip().splitlines()

rows = len(grid)
cols = len(grid[0])

count = 0

for row in range(rows):
    for col in range(cols):

        if grid[row][col] == "#":

            for size in range(1, min(rows - row, cols - col)):

                if (
                    grid[row][col + size] == "#"
                    and grid[row + size][col] == "#"
                    and grid[row + size][col + size] == "#"
                ):
                    count += 1

print("Final Answer:", count)
