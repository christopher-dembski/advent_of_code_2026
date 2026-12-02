import itertools as it


def parse_input(file_name):
    with open(file_name) as f:
        return f.read().strip()


def rearrange_for_longest_distance(program):
    return ''.join(sorted(program, key='rvbgyo'.index))


def solve(file_name, part):
    program = parse_input(file_name)
    if part == 2:
        program = rearrange_for_longest_distance(program)
    waypoint_sequence = it.cycle('oygbvr')
    distance = 0
    for letter in program:
        while letter != next(waypoint_sequence):
            distance += 1
        distance += 1
    return distance


print(solve('inputs/d2a.txt', part=1))
print(solve('inputs/d2a.txt', part=2))
