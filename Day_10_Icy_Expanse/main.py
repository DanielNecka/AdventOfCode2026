with open("input.txt") as f:
    file = [line.strip() for line in f]

result = 1
dp = {0: 0}
bits = {}

for y in range(len(file)):
    if len(file[y]) > 0:
        for x in range(len(file[y])):
            x2, y2 = 0, 0

            if file[y][x] == "@":
                cx, cy = x, y
                visited = ((x, y),)
                d = 0
                best = {}

                while True:
                    if d < 4:
                        nx, ny = cx, cy

                        if d == 0:
                            ny -= 1
                        elif d == 1:
                            ny += 1
                        elif d == 2:
                            nx -= 1
                        else:
                            nx += 1

                        if file[ny][nx] != "#" and (nx, ny) not in visited:
                            cx, cy = nx, ny
                            visited += ((cx, cy),)
                            d = 0

                            if file[cy][cx] == "S":
                                if (cx, cy) not in best or len(visited) - 1 < best[(cx, cy)]:
                                    best[(cx, cy)] = len(visited) - 1
                        else:
                            d += 1

                    else:
                        if len(visited) == 1:
                            break

                        ox, oy = cx, cy
                        visited = visited[:-1]
                        cx, cy = visited[-1]

                        if oy < cy:
                            d = 1
                        elif oy > cy:
                            d = 2
                        elif ox < cx:
                            d = 3
                        else:
                            d = 4

                new_dp = {}

                for shelter, length in best.items():
                    if shelter not in bits:
                        bits[shelter] = 1 << len(bits)

                    for mask, cost in dp.items():
                        if not mask & bits[shelter]:
                            key = mask | bits[shelter]
                            if key not in new_dp or cost + length < new_dp[key]:
                                new_dp[key] = cost + length

                dp = new_dp

    if len(file[y]) == 0 or y == len(file) - 1:
        if bits:
            result *= min(dp.values())
        dp = {0: 0}
        bits = {}

print(result)