with open("input.txt") as f:
    file = [line.strip() for line in f]

result = 1
start = ()
moves = {}
dist = {}
queue = ()

for y in range(len(file)):
    if len(file[y]) > 0:
        for x in range(len(file[y])):
            if file[y][x] != "#":
                if file[y][x] == "@":
                    start += ((x, y),)
                if file[y][x] == "S":
                    dist[(x, y)] = 0
                    queue += ((x, y),)

                around = ()
                for nx, ny in ((x, y - 1), (x, y + 1), (x - 1, y), (x + 1, y)):
                    if file[ny][nx] != "#":
                        around += ((nx, ny),)
                    else:
                        around += ((x, y),)
                moves[(x, y)] = around

    if len(file[y]) == 0 or y == len(file) - 1:
        if start:
            distance = 0

            while queue:
                following = ()
                distance += 1

                for cell in queue:
                    for near in moves[cell]:
                        if near not in dist:
                            dist[near] = distance
                            following += (near,)

                queue = following

            total = 0
            for cell in start:
                total = max(total, dist[cell])

            buckets = {total: {(start, 0)}}
            best = {start: 0}
            found = False

            while buckets and not found:
                total = min(buckets)
                bucket = buckets[total]

                while bucket:
                    state, steps = bucket.pop()

                    if steps > best[state]:
                        continue

                    if steps == total and len(set(state)) == len(state):
                        done = True
                        for cell in state:
                            if dist[cell] != 0:
                                done = False
                        if done:
                            found = True
                            break

                    steps += 1

                    for d in range(4):
                        new_state = ()
                        left = 0

                        for cell in state:
                            near = moves[cell][d]
                            new_state += (near,)
                            if dist[near] > left:
                                left = dist[near]

                        if new_state not in best or steps < best[new_state]:
                            best[new_state] = steps
                            if steps + left not in buckets:
                                buckets[steps + left] = set()
                            buckets[steps + left].add((new_state, steps))

                if not found:
                    del buckets[total]

            if found:
                print("region:", total, "stany:", len(best), flush=True)
                result *= total
            else:
                print("brak rozwiazania")

            start = ()
            moves = {}
            dist = {}
            queue = ()

print(result)