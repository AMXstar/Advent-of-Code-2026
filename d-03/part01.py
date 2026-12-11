from pathlib import Path


INPUT = Path(__file__).with_name("input.txt")


grid = INPUT.read_text().splitlines()


trees = {
    (r, c)
    for r, row in enumerate(grid)
    for c, ch in enumerate(row)
    if ch == "#"
}


count = 0


for r, c in trees:

    for size in range(
        1, min(len(grid) - r, len(grid[0]) - c)
    ):

        if (
            (r + size, c) in trees
            and (r, c + size) in trees
            and (r + size, c + size) in trees
        ):
            count += 1


print("Final Answer:", count)