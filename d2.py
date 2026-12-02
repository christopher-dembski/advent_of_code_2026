import itertools as it

RAINBOW = 'roygbv'


def parse_input(file_name):
    with open(file_name) as f:
        return f.read().strip()


def part_one(file_name):
    program = parse_input(file_name)
    waypoint_sequence = it.cycle(RAINBOW)
    next(waypoint_sequence)  # robot starts on first letter
    distance = 0
    for letter in program:
        while letter != next(waypoint_sequence):
            distance += 1
        distance += 1
    return distance


print(part_one('inputs/d2a.txt'))
