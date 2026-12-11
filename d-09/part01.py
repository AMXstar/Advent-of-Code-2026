from pathlib import Path

from collections import deque


INPUT = Path(__file__).with_name("input.txt")

grid = INPUT.read_text().strip().splitlines()

rows = len(grid)

cols = len(grid[0])


shapes = {
    "|": {0, 2},
    "-": {1, 3},
    "F": {1, 2},
    "7": {2, 3},
    "L": {0, 1},
    "J": {0, 3},
    "#": set()
}


cost = {
    "|": 2,
    "-": 3,
    "F": 5,
    "7": 7,
    "L": 11,
    "J": 13
}


directions = [
    (-1, 0),
    (0, 1),
    (1, 0),
    (0, -1)
]


cells = [
    (r, c)
    for r in range(rows)
    for c in range(cols)
    if grid[r][c] != "#"
]


possible = {
    p: set(cost)
    if grid[p[0]][p[1]] == "."
    else {grid[p[0]][p[1]]}
    for p in cells
}


neighbors = {
    p: [
        (d, (p[0] + dr, p[1] + dc))
        for d, (dr, dc) in enumerate(directions)
    ]
    for p in cells
}


def local_propagate(board, queue):

    while queue:

        p = queue.popleft()
        valid = board[p].copy()

        for d, q in neighbors[p]:

            other = board.get(q, {"#"})

            allowed = {
                (d + 2) % 4 in shapes[s]
                for s in other
            }

            valid = {
                s for s in valid
                if (d in shapes[s]) in allowed
            }

        if not valid:
            return False

        if valid != board[p]:

            board[p] = valid

            queue.extend(
                q for _, q in neighbors[p]
                if q in board
            )

    return True


def score(board):

    return sum(
        cost[next(iter(options))]
        * (1 + r + 1000 * c)

        for (r, c), options in board.items()
        if len(options) == 1
    )


if not local_propagate(possible, deque(cells)):
    raise ValueError("Invalid board")


print("Final Answer:", score(possible))