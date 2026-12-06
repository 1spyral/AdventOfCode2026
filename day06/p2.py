# AOC 2026 Day 6 Problem 2

from collections import defaultdict, deque

with open("input.txt", "r") as f:
    data = f.read()

edges = defaultdict(set)

for line in data.split():
    a_str, nums_str = line.split("-")
    a = int(a_str)
    nums = map(int, nums_str.split(","))

    for b in nums:
        edges[a].add(b)
        edges[b].add(a)

coords = {
    1: (47, 30),
    2: (29, 59),
    3: (56, 35)
}

dists = defaultdict(dict)

def calculate_distances(x):
    q = deque([(x, 0)])
    while q:
        a, dist = q.pop()
        for b in edges[a]:
            if b not in dists[x]:
                dists[x][b] = dist + 1
                q.appendleft((b, dist + 1))

calculate_distances(1)
calculate_distances(2)
calculate_distances(3)

def taxi(x1, y1, x2, y2):
    return abs(x1 - x2) + abs(y1 - y2)

q = deque([1])

while q:
    a = q.pop()
    x, y = coords[a]
    for b in edges[a]:
        if b in coords:
            continue
        candidates = ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1))
        for candidate in candidates:
            valid = True
            for c in coords:
                if taxi(*coords[c], *candidate) != dists[c][b]:
                    valid = False
                    break
            if valid:
                coords[b] = candidate
                calculate_distances(b)
                break
        q.appendleft(b)

x, y = coords[2026]
ans = f"{x},{y}"

print(ans)
