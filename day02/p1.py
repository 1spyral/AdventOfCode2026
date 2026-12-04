# AOC 2026 Day 2 Problem 1

with open("input.txt", "r") as f:
    data = f.read()

positions = {
    "r": 0,
    "o": 1,
    "y": 2,
    "g": 3,
    "b": 4,
    "v": 5
}

pos = 0
ans = 0

for i in data:
    next_pos = positions[i]
    if next_pos == pos:
        ans += 6
    else:
        ans += (next_pos - pos) % 6
    pos = next_pos

print(ans)
