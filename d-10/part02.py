from collections import deque


from heapq import heappush, heappop


from math import prod

with open("input.txt", "r") as file:
    regions = file.read().strip().split("\n\n")


def solve(grid):

    cells = [
        (r, c)
        for r, row in enumerate(grid)
        for c, ch in enumerate(row)
        if ch != "#"
    ]

    ids = {p: i for i, p in enumerate(cells)}

    start = tuple(
        i for i, (r, c) in enumerate(cells)
        if grid[r][c] == "@"
    )

    shelters = {
        i for i, (r, c) in enumerate(cells)
        if grid[r][c] == "S"
    }

    directions = [
        (-1, 0), (1, 0),
        (0, -1), (0, 1)
    ]

    moves = [
        [
            ids.get((r + dr, c + dc), i)
            for i, (r, c) in enumerate(cells)
        ]
        for dr, dc in directions
    ]


    distance = [float("inf")] * len(cells)


    queue = deque(shelters)


    for i in shelters:
        distance[i] = 0


    while queue:
        u = queue.popleft()

        for move in moves:
            v = move[u]

            if distance[v] == float("inf"):
                distance[v] = distance[u] + 1
                queue.append(v)


    def heuristic(state):
        return max(
            (distance[i] for i in state),
            default=0
        )


    def advance(state, d):

        occupied = set(state)

        order = reversed(state) if d in (1, 3) else state

        for u in order:
            v = moves[d][u]

            if v not in occupied:
                occupied.remove(u)
                occupied.add(v)

        return tuple(sorted(occupied))

    best = {start: 0}
    heap = [(heuristic(start), 0, start)]

    while heap:

        _, g, state = heappop(heap)

        if g != best[state]:
            continue

        if all(i in shelters for i in state):
            return g

        for d in range(4):

            new_state = advance(state, d)
            new_cost = g + 1

            if new_cost < best.get(new_state, float("inf")):

                best[new_state] = new_cost

                priority = new_cost + heuristic(new_state)

                heappush(
                    heap,
                    (priority, new_cost, new_state)
                )

    raise ValueError("No solution")


results = []

for i, region in enumerate(regions, 1):

    result = solve(region.splitlines())
    results.append(result)

    print("Region", i, ":", result)


print("Final Answer:", prod(results))
