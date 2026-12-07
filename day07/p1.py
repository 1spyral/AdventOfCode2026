# AOC 2026 Day 7 Problem 1

from collections import deque

with open("input.txt", "r") as f:
    data = f.read()

q = deque()

for line in data.split("\n"):
    q.append(line.split())

coords = {}

def process(args):
    if args[2] == "at":
        X = args[0]
        x, y = map(int, args[3].split(","))

        coords[X] = (x, y)

        return True
    
    if args[2] == "between":
        Z, X, Y = args[0], args[3], args[5]
        if X in coords and Y in coords:
            x1, y1 = coords[X]
            x2, y2 = coords[Y]
            x, y = (x1 + x2) // 2, (y1 + y2) // 2
            coords[Z] = (x, y)

            return True
        return False

    Y, X = args[0], args[4]
    dx, dy = map(int, args[2].split(","))

    if X in coords:
        x1, y1 = coords[X]
        x, y = x1 + dx, y1 + dy
        coords[Y] = (x, y)

        return True
    return False

while q and "SHOVEL" not in coords:
    args = q.popleft()
    if not process(args):
        q.append(args)

x, y = coords["SHOVEL"]

ans = f"{x},{y}"

print(ans)
