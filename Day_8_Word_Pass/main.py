with open("input.txt", "r") as f:
    file = [line.strip() for line in f]

map = file[0].split(" ")[-1]
startPoint = int(file[1].split(" ")[-1])
length = int(file[2].split(" ")[-1])

counter = 0

while len(map) < startPoint + length:
    counter += 1
    map += map[counter - 1 : 2 * counter - 1][::-1]

print(map[startPoint - 1 : startPoint - 1 + length])