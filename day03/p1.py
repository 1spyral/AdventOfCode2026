# AOC 2026 Day 3 Problem 1

with open("input.txt", "r") as f:
    data = f.read()

grid = data.split("\n")

n, m = len(grid[0]), len(grid)

def valid(x, y):
    return x < n and y < m and grid[y][x] == "#"

ans = 0

for y in range(m):
    trees = []
    for x in range(n):
        if valid(x, y):
            for tree in trees:
                width = x - tree
                if valid(tree, y + width) and valid(x, y + width):
                    ans += 1

            trees.append(x)

print(ans)
