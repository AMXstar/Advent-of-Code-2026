from collections import deque

with open("input.txt", "r") as file:
    grid = file.read().strip().splitlines()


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


directions = [(-1, 0), (0, 1), (1, 0), (0, -1)]


possible = [
    [set(cost) if ch == "." else {ch} for ch in row]
    for row in grid
]


cells = [
    (r, c)
    for r in range(rows)
    for c in range(cols)
    if grid[r][c] != "#"
]


neighbors = {
    (r, c): [
        (d, (r + dr, c + dc))
        for d, (dr, dc) in enumerate(directions)
        if 0 <= r + dr < rows
        and 0 <= c + dc < cols
        and grid[r + dr][c + dc] != "#"
    ]
    for r, c in cells
}


def propagate(board):
    queue = deque(cells)

    while True:

        while queue:
            r, c = queue.popleft()
            valid = board[r][c].copy()

            for d, (dr, dc) in enumerate(directions):
                nr = r + dr
                nc = c + dc

                if 0 <= nr < rows and 0 <= nc < cols:
                    other = board[nr][nc]
                else:
                    other = {"#"}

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

            if valid != board[r][c]:
                board[r][c] = valid
                queue.extend(p for _, p in neighbors[r, c])

        forced = {}

        for r, c in cells:
            forced[r, c] = {
                p for d, p in neighbors[r, c]
                if all(d in shapes[s] for s in board[r][c])
            }

        seen = set()

        for start in cells:

            if start in seen:
                continue

            group = {start}
            todo = [start]
            seen.add(start)

            while todo:
                p = todo.pop()

                for q in forced[p]:
                    if q not in seen:
                        seen.add(q)
                        group.add(q)
                        todo.append(q)

            if len(group) == len(cells):
                continue

            if all(len(forced[p]) == 2 for p in group):
                return False

            for r, c in group:

                blocked = {
                    d for d, p in neighbors[r, c]
                    if p in group and p not in forced[r, c]
                }

                valid = {
                    s for s in board[r][c]
                    if not (shapes[s] & blocked)
                }

                if not valid:
                    return False

                if valid != board[r][c]:
                    board[r][c] = valid
                    queue.extend(p for _, p in neighbors[r, c])

        if not queue:
            return True


def solve():
    stack = [possible]

    while stack:
        board = stack.pop()

        if not propagate(board):
            continue

        unknown = [
            (r, c) for r, c in cells
            if len(board[r][c]) > 1
        ]

        if not unknown:
            return board

        r, c = min(
            unknown,
            key=lambda p: len(board[p[0]][p[1]])
        )

        for s in sorted(board[r][c]):
            new = [row.copy() for row in board]
            new[r][c] = {s}
            stack.append(new)

    raise ValueError("No solution")


board = solve()
total = 0


for r, c in cells:
    shape = next(iter(board[r][c]))
    factor = 1 + r + 1000 * c
    total += cost[shape] * factor


print("Final Answer:", total)