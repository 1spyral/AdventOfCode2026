# AOC 2026 Day 6 Problem 1

from collections import defaultdict
from copy import deepcopy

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

while len(edges) > 1:
    new_edges = deepcopy(edges)
    for a in edges.keys():
        if len(edges[a]) < 4:
            for b in edges[a]:
                if b in new_edges and a in new_edges[b]:
                    new_edges[b].remove(a)
            del new_edges[a]
    edges = new_edges

for ans in edges.keys():
    print(ans)
