with open("input.txt", "r") as f:
    field = [row.strip() for row in f.readlines()]

changed = True
while changed:
    changed = False
    new_all = ""

    for x in range(len(field)):
        new_row = ""

        for y in range(len(field[x])):
            if field[x][y] != ".":
                new_row += field[x][y]
            else:
                up = True
                down = True
                left = True
                right = True

                if x == 0:
                    up = False
                elif field[x-1][y] not in ".|F7":
                    up = False

                if x == len(field) - 1:
                    down = False
                elif field[x+1][y] not in ".|LJ":
                    down = False

                if y == 0:
                    left = False
                elif field[x][y-1] not in ".-FL":
                    left = False

                if y == len(field[x]) - 1:
                    right = False
                elif field[x][y+1] not in ".-7J":
                    right = False

                must = 0
                m_up = False
                m_down = False
                m_left = False
                m_right = False
                if x > 0 and field[x-1][y] in "|F7":
                    m_up = True
                    must += 1
                if x < len(field) - 1 and field[x+1][y] in "|LJ":
                    m_down = True
                    must += 1
                if y > 0 and field[x][y-1] in "-FL":
                    m_left = True
                    must += 1
                if y < len(field[x]) - 1 and field[x][y+1] in "-7J":
                    m_right = True
                    must += 1

                if must == 2:
                    up = m_up
                    down = m_down
                    left = m_left
                    right = m_right

                count = 0
                if up:
                    count += 1
                if down:
                    count += 1
                if left:
                    count += 1
                if right:
                    count += 1

                shape = "."
                if count == 2:
                    if up and down:
                        shape = "|"
                    if left and right:
                        shape = "-"
                    if down and right:
                        shape = "F"
                    if down and left:
                        shape = "7"
                    if up and right:
                        shape = "L"
                    if up and left:
                        shape = "J"

                if shape != ".":
                    changed = True
                new_row += shape

        new_all += new_row + "\n"

    field = new_all.strip().split("\n")

total = 0
for x in range(len(field)):
    for y in range(len(field[x])):
        base = 0
        if field[x][y] == "|":
            base = 2
        if field[x][y] == "-":
            base = 3
        if field[x][y] == "F":
            base = 5
        if field[x][y] == "7":
            base = 7
        if field[x][y] == "L":
            base = 11
        if field[x][y] == "J":
            base = 13
        total += base * (1 + x + 1000 * y)

print(total)