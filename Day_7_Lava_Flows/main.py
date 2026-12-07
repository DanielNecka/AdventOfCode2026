with open("input.txt", "r") as f:
    file = [line.strip() for line in f]

map = {}
equations = []

for line in file:
    if not line:
        continue
    line = line.split(" ")

    if line[2] == "at":
        x, y = line[-1].split(",")
        map[line[0]] = (int(x), int(y))
    elif len(line[2].split(",")) > 1:
        dx, dy = line[2].split(",")
        equations.append([{line[0]: 1, line[-1]: -1}, int(dx), int(dy)])
    elif line[2] == "between":
        terms = {}
        terms[line[3]] = terms.get(line[3], 0) + 1
        terms[line[5]] = terms.get(line[5], 0) + 1
        terms[line[0]] = terms.get(line[0], 0) - 2
        equations.append([terms, 0, 0])

# 1. Propagate known points forward and backward until nothing changes
changed = True
while changed:
    changed = False
    for eq in equations:
        terms, rx, ry = eq
        for pt in list(terms.keys()):
            if pt in map:
                x, y = map[pt]
                rx -= terms[pt] * x
                ry -= terms[pt] * y
                del terms[pt]
        eq[1], eq[2] = rx, ry

        if len(terms) == 1:
            pt, w = next(iter(terms.items()))
            map[pt] = (rx // w, ry // w)
            del terms[pt]
            changed = True

# 2. Row-reduce remaining coupled equations so dummy points cancel out
def gcd(a, b):
    while b:
        a, b = b, a % b
    return abs(a)

rem_eqs = [eq for eq in equations if eq[0]]
vars_list = sorted({pt for terms, _, _ in rem_eqs for pt in terms})
rows = [[terms.get(v, 0) for v in vars_list] + [rx, ry] for terms, rx, ry in rem_eqs]

num_vars = len(vars_list)
pivot_row = 0
for col in range(num_vars):
    found = next((r for r in range(pivot_row, len(rows)) if rows[r][col] != 0), None)
    if found is None:
        continue

    rows[pivot_row], rows[found] = rows[found], rows[pivot_row]
    piv = rows[pivot_row][col]
    if piv < 0:
        rows[pivot_row] = [-x for x in rows[pivot_row]]
        piv = -piv

    for r in range(len(rows)):
        if r != pivot_row and rows[r][col] != 0:
            factor = rows[r][col]
            rows[r] = [piv * rows[r][c] - factor * rows[pivot_row][c] for c in range(num_vars + 2)]
            g = 0
            for val in rows[r]:
                if val != 0:
                    g = gcd(g, val)
            if g > 1:
                rows[r] = [val // g for val in rows[r]]

    pivot_row += 1

for row in rows:
    non_zero = [c for c in range(num_vars) if row[c] != 0]
    if len(non_zero) == 1:
        col = non_zero[0]
        map[vars_list[col]] = (row[num_vars] // row[col], row[num_vars + 1] // row[col])

print("Part 1 (SHOVEL):", f"{map['SHOVEL'][0]},{map['SHOVEL'][1]}")
print("Part 2 (X):", f"{map['X'][0]},{map['X'][1]}")