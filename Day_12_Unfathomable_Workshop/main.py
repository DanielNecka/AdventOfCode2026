with open("input.txt") as f:
    lines = [line.strip() for line in f if line.strip()]

rooms = {}
for line in lines:
    if line.startswith('Room '):
        block = rooms[line.split('"')[1]] = []
    else:
        block.append(line)

n = len(rooms["T"][0])
m = len(rooms["T"][-1])
rooms = {name: (block[:n], block[n:]) for name, block in rooms.items()}

def shortest_paths(graph, starts):
    dist = {start: 0 for start in starts}
    waiting = dict(dist)
    while waiting:
        node = min(waiting, key=waiting.get)
        d = waiting.pop(node)
        for neighbor, length in graph[node]:
            if neighbor not in dist or d + length < dist[neighbor]:
                dist[neighbor] = d + length
                waiting[neighbor] = d + length
    return dist

def keep_doors(graph, size):
    doors = [(r, c) for r, c in graph if r in (0, size - 1) or c in (0, size - 1)]
    result = []
    for start in doors:
        dist = shortest_paths(graph, [start])
        for end in doors:
            if start < end and end in dist:
                result.append((start, end, dist[end]))
    return result

def add_edge(graph, a, b, length):
    graph.setdefault(a, []).append((b, length))
    graph.setdefault(b, []).append((a, length))

def connect_neighbors(graph):
    for r, c in list(graph):
        for other in ((r + 1, c), (r, c + 1)):
            if other in graph and all(node != other for node, _ in graph[(r, c)]):
                add_edge(graph, (r, c), other, 1)

def combine(layout, blocks, size):
    graph = {}
    for row in range(n):
        for col in range(n):
            top, left = row * size, col * size
            for (r1, c1), (r2, c2), length in blocks[layout[row][col]]:
                add_edge(graph, (top + r1, left + c1), (top + r2, left + c2), length)
    connect_neighbors(graph)
    return graph

blocks = {}
for name, (_, tiles) in rooms.items():
    graph = {(r, c): [] for r in range(m) for c in range(m) if tiles[r][c] == '.'}
    connect_neighbors(graph)
    blocks[name] = keep_doors(graph, m)

size = m
for _ in range(8):
    blocks = {name: keep_doors(combine(layout, blocks, size), size * n)
              for name, (layout, _) in rooms.items()}
    size *= n

workshop = combine(rooms["T"][0], blocks, size)
size *= n

dist = shortest_paths(workshop, [(r, c) for r, c in workshop if c == 0])
ends = [d for (r, c), d in dist.items() if c == size - 1]
if ends:
    print(min(ends))
else:
    print("Brak drogi. Pokoje:", len(rooms), "przepis:", n, "pokój:", m)