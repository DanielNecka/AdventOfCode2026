with open("input.txt") as f:
    file = [line.strip() for line in f]

acc = 2026

for line in file:
    line = line.split()
    if len(line) == 5:
        if line[3] == '+':
            acc += int(line[4])
        elif line[3] == '-':
            acc = int(line[2]) - acc

    elif len(line) == 9:
        if (line[7] == '<' and acc < int(line[8])) or (line[7] == '>' and acc > int(line[8])):
            if line[3] == '+':
                acc += int(line[4])
            elif line[3] == '-':
                acc = int(line[2]) - acc

print(acc)