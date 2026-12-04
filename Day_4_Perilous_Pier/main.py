def instructions(code):
    for p in range(1, len(code) + 1):
        flag = True

        for x in range(0, len(code)):
            if code[x] != "?":
                for y in range(x, len(code), p):
                    if code[y] != "?" and code[x] != code[y]:
                        flag = False
                        break
        if flag:
            return p

with open("input.txt", "r") as f:
    barecodes = [line.strip() for line in f]

code = "".join(barecodes)
numberOfInstructions = 0

for barecode in barecodes:
    numberOfInstructions += instructions(barecode)

print(f"Numbers of instruction for codes: {numberOfInstructions}")
print(f"Numbers of instruction for one code: {instructions(code)}")