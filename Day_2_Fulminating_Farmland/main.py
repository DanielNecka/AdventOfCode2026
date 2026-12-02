robotInstrucion = open("input.txt", "r").read()
field = "roygbv"

def countRobotMoves(robotInstrucion, field):
    moves = 0
    position = 0

    for instruction in robotInstrucion:
        while True:
            position += 1
            moves += 1
            if position == 6:
                position = 0

            if instruction == field[position]:
                break

    return (moves)

def rearrangeRobotInstruction(robotInstrucion, field):
    optimalRout = ""
    position = 0

    while robotInstrucion != "":
        best = None
        bestDistance = 0
        bestPosition = 0

        for waypoint in ['r', 'o', 'y', 'g', 'b', 'v']:
            if waypoint not in robotInstrucion:
                continue

            pos = position
            moves = 0
            while True:
                pos += 1
                moves += 1
                if pos == 6:
                    pos = 0
                if waypoint == field[pos]:
                    break

            if moves > bestDistance:
                bestDistance = moves
                best = waypoint
                bestPosition = pos

        for instruction in robotInstrucion:
            if instruction == best:
                optimalRout += best

        robotInstrucion = robotInstrucion.replace(best, '')
        position = bestPosition

    return optimalRout

print(f"Robot moves {countRobotMoves(robotInstrucion, field)} times")
print(f"Robots moves {countRobotMoves(rearrangeRobotInstruction(robotInstrucion, field), field)} in optimal rout")