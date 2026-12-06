# AOC 2026 Day 5 Problem 1

with open("input.txt", "r") as f:
    data = f.read()

def decode(button):
    if button == "[bksp]":
        return ("bksp", 0, 0)
    if button == "[oct]":
        return ("oct", 0, 0)
    if "->" in button:
        a, b = map(int, button[1:-1].split("->"))
        return ("->", a, b)
    if "/" in button:
        a = int(button[2:-1])
        return ("/", a, 0)
    if "*" in button:
        a = int(button[2:-1])
        return ("*", a, 0)
    a = int(button[1:-1])
    return ("append", a, 0)

ans = 0
numbers = set()

buttons = list(map(decode, data.split()))

def press(x, instruction, a, b):
    if instruction == "bksp":
        return x // 10
    if instruction == "oct":
        factor = 1
        out = 0
        while x != 0:
            out += x % 8 * factor
            factor *= 10
            x //= 8
        return out
    if instruction == "->":
        if x == a:
            return b
        factor = 1
        out = 0
        while x != 0:
            i = x % 10
            if i == a:
                out += factor * b
            else:
                out += factor * i
            factor *= 10
            x //= 10
        return out
    if instruction == "/":
        return x // a
    if instruction == "*":
        return x * a
    else:
        return x * 10 + a

def traverse(x = 0, level = 0):
    if x not in numbers:
        numbers.add(x)
        global ans
        ans += x

    if level == 3:
        return

    for instruction, a, b in buttons:
        traverse(press(x, instruction, a, b), level + 1)

traverse()

print(ans)
