f = open("input.txt", "r")
data = {}

for line in f:
    if line.strip() in data.keys():
        data[line.strip()] += 1
    else:
        data[line.strip()] = 1

data = sorted(data.items(), key=lambda x: x[1])

top3 = [data[x][0][::-1] for x in range(3)]
print(f"Multiplication of 3 mods commond ids: {int(top3[0]) * int(top3[1]) * int(top3[2])}")

least3 = [data[x][0] for x in range(3)]
print(f"Multiplication of 3 mods least ids:: {int(least3[0]) * int(least3[1]) * int(least3[2])}")