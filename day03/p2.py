# AOC 2026 Day 3 Problem 2

with open("input.txt", "r") as f:
    data = f.read()

grid = data.split("\n")

n, m = len(grid[0]), len(grid)

def valid(x, y):
    return 0 <= x < n and 0 <= y < m and grid[y][x] == "#"

ans = 0

trees = []
for y in range(m):
    for x in range(n):
        if valid(x, y):
            for tx, ty in trees:
                ox = x - tx
                oy = y - ty

                if x > tx and valid(x + oy, y - ox) and valid(tx + oy, ty - ox):
                    ans += 1

            trees.append((x, y))

print(ans)
