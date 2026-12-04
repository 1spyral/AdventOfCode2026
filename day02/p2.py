# AOC 2026 Day 2 Problem 2

from collections import Counter

with open("input.txt", "r") as f:
    data = f.read()

freq = Counter(data)

positions = {
    "r": 0,
    "o": 1,
    "y": 2,
    "g": 3,
    "b": 4,
    "v": 5
}

colors = "vbgyo"

pos = "r"
ans = 6 * freq["r"]

for color in colors:
    if color in freq:
        ans += (positions[color] - positions[pos]) % 6
        ans += 6 * (freq[color] - 1)
        pos = color

print(ans)
