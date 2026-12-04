# AOC 2026 Day 4 Problem 1

with open("input.txt", "r") as f:
    data = f.read()

ans = 0

for barcode in data.split():
    length = len(barcode)
    for i in range(1, length + 1): # instruction length
        valid = True
        instruction = ["?"] * i
        for j in range(0, length, i): # index in barcode
            for k in range(i): # index in instruction
                if j + k == length:
                    break
                if instruction[k] == "?":
                    instruction[k] = barcode[j + k]
                elif barcode[j + k] == "?":
                    pass
                elif barcode[j + k] == instruction[k]:
                    pass
                else:
                    valid = False
                    break
            if not valid:
                break
        if valid:
            ans += i
            break

print(ans)
