# AOC 2026 Day 1 Problem 2

from collections import Counter

with open("input.txt", "r") as f:
    data = f.read()

ids = map(int, data.split("\n"))

counter = Counter(ids)

ids_asc = sorted(counter.items(), key = lambda x : x[1])

ans = ids_asc[0][0] * ids_asc[1][0] * ids_asc[2][0]

print(ans)
