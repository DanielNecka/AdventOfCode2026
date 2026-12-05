def count(start, operation):
    result = start
    ope = []

    for addend in operation:
        if addend.isdigit():
            if result != 0:
                result = int(f"{result}{addend}")
            else:
                result = int(addend)
            ope = list(str(result))
        elif addend[0] == "*":
            result *= int(addend[1:])
            ope = list(str(result))
        elif addend[0] == "/":
            result //= int(addend[1:])
            ope = list(str(result))
        elif addend == "bksp":
            if ope:
                ope.pop()
                text = "".join(ope)
                if text == "" or text == "-":
                    result = 0
                else:
                    result = int(text)
                ope = list(str(result))
        elif addend == "oct":
            result = int(f"{result:o}")
            ope = list(str(result))
        elif len(addend) == 4 and addend[1:3] == "->":
            result = int(str(result).replace(addend[0], addend[3]))
            ope = list(str(result))

    return result

with open("input.txt", "r") as file:
    buttons = [item for button in file for item in button.strip().replace("[", "").replace("]", "").split(" ")]

seen = {0}
to_check = {0}

while to_check:
    number = to_check.pop()

    for button in buttons:
        new = count(number, [button])

        if len(str(new)) <= 4 and new not in seen:
            seen.add(new)
            to_check.add(new)

print(sum(seen))