from pathlib import Path

from collections import defaultdict, deque

from math import isqrt


INPUT = Path(__file__).with_name("input.txt")


graph = defaultdict(set)


for line in INPUT.read_text().splitlines():

    if not line.strip():
        continue

    left, right = line.split("-", 1)
    a = int(left)

    for item in right.split(","):

        b = int(item)

        graph[a].add(b)
        graph[b].add(a)


def bfs(start):

    dist = {start: 0}
    queue = deque([start])

    while queue:

        u = queue.popleft()

        for v in graph[u]:

            if v not in dist:

                dist[v] = dist[u] + 1
                queue.append(v)

    return dist


side = isqrt(len(graph))


if side * side != len(graph):
    raise ValueError("Not a square grid")


if side == 1:

    positions = {
        next(iter(graph)): (0, 0)
    }

else:

    corners = [
        u for u in graph
        if len(graph[u]) == 2
    ]

    a = corners[0]
    da = bfs(a)

    b = next(
        u for u in corners
        if da[u] == side - 1
    )

    db = bfs(b)

    positions = {}

    for u in graph:

        x = (da[u] - db[u] + side - 1) // 2
        y = da[u] - x

        positions[u] = (x, y)


center = (side // 2, side // 2)


answer = next(
    u for u, p in positions.items()
    if p == center
)


print("Final Answer:", answer)