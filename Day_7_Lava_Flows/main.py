with open("input.txt", "r") as f:
    file = [line.strip() for line in f]

map = {}
temp = []

while "SHOVEL" not in map.keys():
    for line in file:
        line = line.split(" ")

        if len(line[-1].split(",")) > 1 and line[-1].split(",")[0].isdigit() and line[-1].split(",")[1].isdigit():
            map[line[0]] = (int(line[-1].split(",")[0]), int(line[-1].split(",")[1]))
        elif len(line[2].split(",")) > 1:
            if line[-1] in map.keys():
                x, y = map[line[-1]]

                map[line[0]] = (x + int(line[2].split(",")[0]), y + int(line[2].split(",")[1]))
        elif line[2] == "between":
            if line[3] in map.keys() and line[5] in map.keys():
                x, y = map[line[3]]
                x2, y2 = map[line[5]]

                map[line[0]] = ((int(x) + int(x2)) // 2, (int(y) + int(y2)) // 2)

print(map["SHOVEL"])