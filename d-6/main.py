from collections import deque

graph = {}

with open("input.txt", "r") as file:
    for line in file:
        a, neighbors = line.strip().split("-")
        a = int(a)

        for b in neighbors.split(","):
            b = int(b)

            graph.setdefault(a, set()).add(b)
            graph.setdefault(b, set()).add(a)


corners = []

for light in graph:
    if len(graph[light]) == 2:
        corners.append(light)


def bfs(start):
    queue = deque([start])
    distance = {start: 0}

    while queue:
        light = queue.popleft()

        for neighbor in graph[light]:
            if neighbor not in distance:
                distance[neighbor] = distance[light] + 1
                queue.append(neighbor)

    return distance


A = corners[0]
da = bfs(A)

B = min(
    (c for c in corners if c != A),
    key=da.get
)

db = bfs(B)
side = da[B]

coords = {}

for light in graph:
    x = (da[light] - db[light] + side) // 2
    y = da[light] - x

    coords[light] = (x, y)


anchors = {
    1: (47, 30),
    2: (29, 59),
    3: (56, 35)
}


def transform(point, swap, sx, sy):
    x, y = point

    if swap:
        x, y = y, x

    return sx * x, sy * y


for swap in (False, True):
    for sx in (1, -1):
        for sy in (1, -1):

            x, y = transform(coords[1], swap, sx, sy)

            tx = anchors[1][0] - x
            ty = anchors[1][1] - y

            def position(light):
                x, y = transform(coords[light], swap, sx, sy)
                return x + tx, y + ty

            if all(position(light) == point
                   for light, point in anchors.items()):

                x, y = position(2026)

                print(f"Final Answer: {x},{y}")
