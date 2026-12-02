# AOC 2026 Day 1 Problem 1

from collections import Counter

with open("input.txt", "r") as f:
    data = f.read()

ids = map(int, data.split("\n"))

counter = Counter(ids)

top = [id for id, _ in counter.most_common(3)]

ans = top[0] * top[1] * top[2]

print(ans)
