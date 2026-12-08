# disjoint set attempt at p2: i really like this question, and i expanded on my p1 solution with a disjoint set. i think my solution is really sophisticated considering its hand written in the ai age, but its a shame that it doesnt cover all the necessary cases. either way ive thought of the intended solution involving linear algebra, and will implement that instead lol

# AOC 2026 Day 7 Problem 2

from collections import deque

with open("input.txt", "r") as f:
    data = f.read()

q = deque()

for line in data.split("\n"):
    q.append(line.split())

coords = {}

parents = {}
offsets = {}

def find(X):
    if X not in parents:
        parents[X] = X
        offsets[X] = 0, 0
        return X, (0, 0)
    if parents[X] == X:
        return X, (0, 0)

    if X in coords:
        # print("hi", X)
        x, y = coords[X]
        dx, dy = offsets[X]
        set_coord(parents[X], x - dx, y - dy)
    
    parent, parent_offset = find(parents[X])
    parents[X] = parent
    offsets[X] = offsets[X][0] + parent_offset[0], offsets[X][1] + parent_offset[1]

    if parent in coords:
        x, y = coords[parent]
        dx, dy = offsets[X]
        coords[X] = x + dx, y + dy
        # print("hi", X)

    return parent, offsets[X]

def add(X, Y, dx, dy):
    pX, poX = find(X)
    pY, poY = find(Y)
    dox, doy = poY
    
    if pX == pY:
        return

    parents[pY] = X
    offsets[pY] = offsets[pY][0] - dox + dx, offsets[pY][1] - doy + dy

def set_coord(X, x, y):
    coords[X] = x, y
    find(X)

def process(args):
    if args[2] == "at":
        X = args[0]
        x, y = map(int, args[3].split(","))

        set_coord(X, x, y)

        return True
    
    if args[2] == "between":
        Z, X, Y = args[0], args[3], args[5]
        if X in coords and Y in coords:
            x1, y1 = coords[X]
            x2, y2 = coords[Y]
            x, y = (x1 + x2) // 2, (y1 + y2) // 2
            set_coord(Z, x, y)

            return True
        if Y in coords and Z in coords:
            x1, y1 = coords[Y]
            x2, y2 = coords[Z]
            dx, dy = x2 - x1, y2 - y1
            x, y = x2 + dx, y2 + dy
            set_coord(X, x, y)

            return True
        if X in coords and Z in coords:
            x1, y1 = coords[X]
            x2, y2 = coords[Z]
            dx, dy = x2 - x1, y2 - y1
            x, y = x2 + dx, y2 + dy
            set_coord(Y, x, y)

            return True

        if X in coords and find(Y)[0] == find(Z)[0]:
            x1, y1 = offsets[Y]
            x2, y2 = offsets[Z]
            dx, dy = x2 - x1, y2 - y1

            x, y = coords[X][0] - dx, coords[X][1] - dy

            set_coord(Z, x, y)
            find(Y)
            return True
        if Y in coords and find(X)[0] == find(Z)[0]:
            x1, y1 = offsets[X]
            x2, y2 = offsets[Z]
            dx, dy = x2 - x1, y2 - y1

            x, y = coords[Y][0] - dx, coords[Y][1] - dy

            set_coord(Z, x, y)
            find(X)
            return True
        if Z in coords and find(Y)[0] == find(X)[0]:
            x1, y1 = offsets[X]
            x2, y2 = offsets[Y]
            dx, dy = x2 - x1, y2 - y1
            x, y = coords[Z][0] + dx // 2, coords[Z][1] + dy // 2

            set_coord(Y, x, y)
            find(X)
            return True

        if find(X)[0] == find(Y)[0]:
            x1, y1 = offsets[X]
            x2, y2 = offsets[Y]
            dx, dy = x2 - x1, y2 - y1
            add(X, Z, dx // 2, dy // 2)
            return False
        if find(Y)[0] == find(Z)[0]:
            x1, y1 = offsets[Y]
            x2, y2 = offsets[Z]
            dx, dy = x2 - x1, y2 - y1

            add(Z, X, dx, dy)
            return False
        if find(X)[0] == find(Z)[0]:
            print("hi")
            x1, y1 = offsets[X]
            x2, y2 = offsets[Z]
            dx, dy = x2 - x1, y2 - y1

            add(Z, Y, dx, dy)
            
        return False

    Y, X = args[0], args[4]
    dx, dy = map(int, args[2].split(","))

    if X in coords:
        x1, y1 = coords[X]
        x, y = x1 + dx, y1 + dy
        set_coord(Y, x, y)

        return True
    if Y in coords:
        x1, y1 = coords[Y]
        x, y = x1 - dx, y1 - dy
        set_coord(X, x, y)

        return True

    add(X, Y, dx, dy)
    return True

while q and "X" not in coords:
    args = q.popleft()
    if not process(args):
        q.append(args)
    # print(len(parents))

    for i in list(parents.keys()):
        find(i)
        if i in coords:
            del parents[i]

x, y = coords["X"]

ans = f"{x},{y}"

print(ans)
