with open("input.txt", "r") as f:
    field = [row.strip() for row in f.readlines()]

squares = 0

for row in range(len(field)):
    xCoordynate = []

    for i in range(len(field[row])):
        if field[row][i] == "#":
            xCoordynate.append(i)

    for x in range(len(xCoordynate)):
        distance = []

        if x != len(xCoordynate) - 1:
            for xCord in xCoordynate:
                if xCord - xCoordynate[x] > 0:
                    distance.append(xCord - xCoordynate[x])

            for distance in distance:
                if (row + distance < len(field) and
                        x + distance < len(field) and
                        field[row][xCoordynate[x]] == field[row][xCoordynate[x] + distance] and
                        field[row][xCoordynate[x]] == field[row + distance][xCoordynate[x]] and
                        field[row][xCoordynate[x]] == field[row + distance][xCoordynate[x] + distance]):
                    squares += 1

print(f"Number of squares: {squares}")
