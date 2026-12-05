def count(operation):
    result = 0
    ope = []

    for addend in operation:
        if addend.isdigit():
            if result != 0:
                result = int(f"{result}{addend}")
            else:
                result = int(addend)
            ope = list(str(result))
        elif addend[0] == "*":
            result *= int(addend[1])
            ope = list(str(result))
        elif addend[0] == "/":
            result //= int(addend[1])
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

    if result not in instruction:
        instruction[result] = operation
    elif len(instruction[result]) > len(operation):
        instruction[result] = operation

with open("input.txt", "r") as file:
    buttons = [item for button in file for item in button.strip().replace("[", "").replace("]", "").split(" ")]

possibleInstruction = [[]]
instruction = {}

for i in range(0, len(buttons)):
    if [buttons[i]] not in possibleInstruction:
        count([buttons[i]])

    for x in range(0, len(buttons)):
        if [buttons[i], buttons[x]] not in possibleInstruction:
            count([buttons[i], buttons[x]])

        for y in range(0, len(buttons)):
            if [buttons[i], buttons[x], buttons[y]] not in possibleInstruction:
                count([buttons[i], buttons[x], buttons[y]])

print(sum(instruction.keys()))