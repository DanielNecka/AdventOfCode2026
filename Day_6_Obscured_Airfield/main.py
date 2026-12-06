with open("input.txt", "r") as f:
    lines = [line.strip() for line in f]

connections = {}

for line in lines:
    mainLight, temp = line.split("-")
    mainLight = int(mainLight)
    connections.setdefault(mainLight, set())
    for light in temp.split(","):
        light = int(light)
        connections.setdefault(light, set())
        connections[mainLight].add(light)
        connections[light].add(mainLight)

row = []
for light, neighbors in connections.items():
    if len(neighbors) == 2:
        row = [light, list(neighbors)[0]]
        break

while len(connections[row[-1]]) == 3:
    for n in connections[row[-1]]:
        if n not in row and len(connections[n]) < 4:
            row.append(n)
            break

pos = {light: (0, c) for c, light in enumerate(row)}
r = 1

while len(pos) < len(connections):
    nextRow = []
    for light in row:
        for n in connections[light]:
            if n not in pos:
                pos[n] = (r, len(nextRow))
                nextRow.append(n)
                break
    row = nextRow
    r += 1

center = r // 2
for light, coords in pos.items():
    if coords == (center, center):
        print(f"Center light: {light}")
        break

r1, c1 = pos[1]
r2, c2 = pos[2]
r3, c3 = pos[3]
rt, ct = pos[2026]

det = (r2 - r1) * (c3 - c1) - (c2 - c1) * (r3 - r1)
a = ((rt - r1) * (c3 - c1) - (ct - c1) * (r3 - r1)) / det
b = ((r2 - r1) * (ct - c1) - (c2 - c1) * (rt - r1)) / det

x2026 = round(47 + a * (29 - 47) + b * (56 - 47))
y2026 = round(30 + a * (59 - 30) + b * (35 - 30))

print(f"Coordinates for 2026: {x2026},{y2026}")