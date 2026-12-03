with open("input.txt", "r") as f:
    field = [row.strip() for row in f.readlines()]

squares = 0

for row in range(len(field)):
    for col in range(len(field[row])):
        if field[row][col] == "#":
            posibleTransition = []

            for x in range(1, len(field[row]) - col):
                for y in range(len(field) - row - x):
                    posibleTransition.append([x, y])

            for x, y in posibleTransition:
                if (col - y >= 0 and
                    field[row][col] == field[row + y][col + x] and
                    field[row][col] == field[row + x][col - y] and
                    field[row][col] == field[row + y + x][col + x - y]):
                    squares += 1

print(f"Number of squares: {squares}")