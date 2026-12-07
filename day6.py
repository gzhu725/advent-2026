
# needed help for this entire problem - credits to Jonathan Paulson

from collections import defaultdict, deque

graph = defaultdict(list)

with open("input.txt") as f:
    for line in f:
        light, connections = line.strip().split("-")
        light = int(light)

        for neighbor in map(int, connections.split(",")):
            graph[light].append(neighbor)
            graph[neighbor].append(light)


# PART 1

def bfs(start):
    distances = {start: 0}
    queue = deque([start])

    while queue:
        curr = queue.popleft()

        for neighbor in graph[curr]:
            if neighbor not in distances:
                distances[neighbor] = distances[curr] + 1
                queue.append(neighbor)

    return max(distances.values())


res1 = min(graph, key=bfs)
print(res1)


# PART 2

C = {
    1: (47, 30),
    2: (29, 59),
    3: (56, 35)
}


# BFS that returns distances to ALL lights
def bfs_distances(start):
    distances = {start: 0}
    queue = deque([start])

    while queue:
        curr = queue.popleft()

        for neighbor in graph[curr]:
            if neighbor not in distances:
                distances[neighbor] = distances[curr] + 1
                queue.append(neighbor)

    return distances


# Get BFS distances from lights with exactly 2 neighbors
Ds = []

for light in graph:
    if len(graph[light]) == 2:
        Ds.append(bfs_distances(light))


# Find lights whose distances are the same from all selected starts
# (Useful for identifying the center)
for light in graph:
    if all(D[light] == Ds[0][light] for D in Ds):
        print("Center:", light)


# Find possible coordinates for light 1, 2, and 3
OPTS = {idx: [] for idx in range(len(Ds))}

for idx in range(len(Ds)):
    for x in range(100):
        for y in range(100):
            ok = True

            for name, (xx, yy) in C.items():
                dname = abs(x - xx) + abs(y - yy)

                if dname != Ds[idx][name]:
                    ok = False
                    break

            if ok:
                OPTS[idx].append((x, y))


# Find coordinates of light 2026
for x in range(100):
    for y in range(100):
        ok = True

        for idx in range(len(Ds)):
            if not OPTS[idx]:
                ok = False
                break

            px, py = OPTS[idx][0]

            d_idx = abs(x - px) + abs(y - py)

            if d_idx != Ds[idx][2026]:
                ok = False
                break

        if ok:
            print(f"{x},{y}")
