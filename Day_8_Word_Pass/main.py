with open("input.txt", "r") as f:
    file = [line.strip() for line in f]

map = file[0].split(" ")[-1]
startPoint = int(file[1].split(" ")[-1]) + 100000000000000
length = int(file[2].split(" ")[-1])

password = ""

for i in range(length):
    p = startPoint - 1 + i

    while p >= len(map):
        counter = (int((8 * (p - len(map)) + 1) ** 0.5) + 1) // 2
        k = p - (len(map) + counter * (counter - 1) // 2)
        p = 2 * counter - 2 - k

    password += map[p]

print(password)