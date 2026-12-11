from pathlib import Path

from heapq import heappush, heappop

from math import prod

import re


INPUT = Path(__file__).with_name("input.txt")

regions = re.split(
    r"\n[ \t]*\n",
    INPUT.read_text().strip()
)


def solve(grid):

    cells = {
        (r, c): i

        for i, (r, c) in enumerate(
            (r, c)
            for r, row in enumerate(grid)
            for c, ch in enumerate(row)
            if ch != "#"
        )
    }

    source = len(cells)
    sink = source + 1

    graph = [
        [] for _ in range(sink + 1)
    ]

    robots = sum(
        row.count("@") for row in grid
    )

    def add(u, v, cap, cost):

        graph[u].append([
            v, cap, cost, len(graph[v])
        ])

        graph[v].append([
            u, 0, -cost, len(graph[u]) - 1
        ])

    for (r, c), u in cells.items():

        if grid[r][c] == "@":
            add(source, u, 1, 0)

        if grid[r][c] == "S":
            add(u, sink, 1, 0)

        for dr, dc in [
            (-1, 0),
            (1, 0),
            (0, -1),
            (0, 1)
        ]:

            v = cells.get((r + dr, c + dc))

            if v is not None:
                add(u, v, robots, 1)

    n = len(graph)
    potential = [0] * n

    total = 0

    for _ in range(robots):

        dist = [float("inf")] * n
        prev = [None] * n

        dist[source] = 0

        heap = [(0, source)]

        while heap:

            d, u = heappop(heap)

            if d != dist[u]:
                continue

            for i, (v, cap, cost, rev) in enumerate(graph[u]):

                nd = (
                    d + cost
                    + potential[u]
                    - potential[v]
                )

                if cap and nd < dist[v]:

                    dist[v] = nd
                    prev[v] = (u, i)

                    heappush(heap, (nd, v))

        if prev[sink] is None:
            raise ValueError("No solution")

        for u in range(n):

            if dist[u] != float("inf"):
                potential[u] += dist[u]

        v = sink

        while v != source:

            u, i = prev[v]
            edge = graph[u][i]

            edge[1] -= 1

            graph[v][edge[3]][1] += 1

            total += edge[2]

            v = u

    return total


results = [
    solve(region.splitlines())
    for region in regions
]


print("Regions:", results)


print("Final Answer:", prod(results))