with open("input.txt", "r") as f:
    barecodes = [line.strip() for line in f]

numberOfInstructions = 0

for code in barecodes:
    for p in range(1, len(code) + 1):
        flag = True

        for x in range(0, len(code)):
            if code[x] != "?":
                for y in range(x, len(code), p):
                    if code[y] != "?" and code[x] != code[y]:
                        flag = False
                        break

        if flag:
            numberOfInstructions += p
            break

print(numberOfInstructions)