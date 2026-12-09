with open("input.txt", "r") as f:
    field = [row.strip() for row in f.readlines()]

H = len(field)
W = len(field[0])
W2 = W + 2

# plansza z ramka z '#', zeby nie sprawdzac wychodzenia poza plansze
g = "#" * W2
for row in field:
    g += "#" + row + "#"
g += "#" * W2

# kierunki: 0 = gora, 1 = dol, 2 = lewo, 3 = prawo; przeciwny kierunek to d ^ 1
off = {0: -W2, 1: W2, 2: -1, 3: 1}

# E[c*4+d] = czy z pola c wychodzi polaczenie w kierunku d: -1 nie wiadomo, 0 nie, 1 tak
E = {}
total = 0
for c in range(len(g)):
    if g[c] != "#":
        total += 1
        for d in range(4):
            E[c * 4 + d] = -1

for c in range(len(g)):
    if g[c] != "#":
        for d in range(4):
            if g[c + off[d]] == "#":
                E[c * 4 + d] = 0
        if g[c] != ".":
            want = {0: g[c] in "|LJ", 1: g[c] in "|F7", 2: g[c] in "-7J", 3: g[c] in "-FL"}
            for d in range(4):
                if want[d]:
                    val = 1
                else:
                    val = 0
                E[c * 4 + d] = val
                E[(c + off[d]) * 4 + (d ^ 1)] = val

# dedukcja jak w czesci 1: powtarzaj, az nic sie nie zmieni
changed = True
while changed:
    changed = False
    for c in range(len(g)):
        if g[c] != "#":
            ones = 0
            unk = 0
            for d in range(4):
                if E[c * 4 + d] == 1:
                    ones += 1
                elif E[c * 4 + d] == -1:
                    unk += 1
            if unk > 0 and (ones == 2 or ones + unk == 2):
                if ones == 2:
                    val = 0
                else:
                    val = 1
                for d in range(4):
                    if E[c * 4 + d] == -1:
                        E[c * 4 + d] = val
                        E[(c + off[d]) * 4 + (d ^ 1)] = val
                changed = True

# zbior polaczonych pol (union-find z mozliwoscia cofania)
par = {}
sz = {}
for c in range(len(g)):
    if g[c] != "#":
        par[c] = c
        sz[c] = 1
hist = {}
hlen = 0

for c in range(len(g)):
    if g[c] != "#":
        for d in range(1, 4, 2):
            if E[c * 4 + d] == 1:
                ra = c
                while par[ra] != ra:
                    ra = par[ra]
                rb = c + off[d]
                while par[rb] != rb:
                    rb = par[rb]
                if ra != rb:
                    if sz[ra] < sz[rb]:
                        ra, rb = rb, ra
                    par[rb] = ra
                    sz[ra] += sz[rb]

# krawedzie, o ktorych nadal nic nie wiadomo (kazda tylko raz: w dol i w prawo)
EC = {}
ED = {}
M = 0
for c in range(len(g)):
    if g[c] != "#":
        for d in range(1, 4, 2):
            if E[c * 4 + d] == -1:
                EC[M] = c
                ED[M] = d
                M += 1

# przeszukiwanie z cofaniem po niepewnych krawedziach
T = {}
HM = {}
i = 0
if M > 0:
    T[0] = 0

while 0 <= i < M:
    c = EC[i]
    d = ED[i]
    nb = c + off[d]

    if T[i] > 0:
        E[c * 4 + d] = -1
        E[nb * 4 + (d ^ 1)] = -1
        while hlen > HM[i]:
            hlen -= 1
            b = hist[hlen]
            a = par[b]
            sz[a] -= sz[b]
            par[b] = b

    if T[i] == 2:
        i -= 1
        continue

    v = T[i]
    T[i] += 1
    HM[i] = hlen
    E[c * 4 + d] = v
    E[nb * 4 + (d ^ 1)] = v

    ok = True
    for k in range(2):
        if k == 0:
            cell = c
        else:
            cell = nb
        ones = 0
        unk = 0
        for e in range(4):
            if E[cell * 4 + e] == 1:
                ones += 1
            elif E[cell * 4 + e] == -1:
                unk += 1
        if ones > 2 or ones + unk < 2:
            ok = False

    if ok and v == 1:
        ra = c
        while par[ra] != ra:
            ra = par[ra]
        rb = nb
        while par[rb] != rb:
            rb = par[rb]
        if ra == rb:
            if sz[ra] != total:
                ok = False
        else:
            if sz[ra] < sz[rb]:
                ra, rb = rb, ra
            par[rb] = ra
            sz[ra] += sz[rb]
            hist[hlen] = rb
            hlen += 1

    if ok:
        i += 1
        if i < M:
            T[i] = 0

if i < M:
    print("brak rozwiazania")
else:
    answer = 0
    for x in range(H):
        row = ""
        for y in range(W):
            c = (x + 1) * W2 + (y + 1)
            if g[c] == "#":
                row += "#"
            else:
                up = E[c * 4] == 1
                down = E[c * 4 + 1] == 1
                left = E[c * 4 + 2] == 1
                right = E[c * 4 + 3] == 1
                base = 0
                s = "?"
                if up and down:
                    s = "|"
                    base = 2
                if left and right:
                    s = "-"
                    base = 3
                if down and right:
                    s = "F"
                    base = 5
                if down and left:
                    s = "7"
                    base = 7
                if up and right:
                    s = "L"
                    base = 11
                if up and left:
                    s = "J"
                    base = 13
                row += s
                answer += base * (1 + x + 1000 * y)
        print(row)
    print(answer)