from copy import deepcopy
import itertools as it

DIRECTION_VECTORS = ((0, 1), (1, 0), (0, -1), (-1, 0))  # Right -> Down -> Left -> Up


### Shared Helpers ###

def parse_input(file_name):
    with open(file_name) as f:
        lines = f.read().strip().split()
    split_lines = (line.split('-') for line in lines)
    return {int(from_light): set(map(int, to_lights.split(',')))
            for from_light, to_lights in split_lines}


def two_way_connections(one_way_connections):
    two_way = deepcopy(one_way_connections)
    for from_light, to_lights in one_way_connections.items():
        for to_light in to_lights:
            if to_light not in two_way:
                two_way[to_light] = set()
            two_way[to_light].add(from_light)
    return two_way


def display_grid(grid):
    print('\n'.join(' '.join('....' if element is None else str(element).zfill(4) for element in row) for row in grid))


### Part One ###

def part_one(file_name):
    connections = two_way_connections(parse_input(file_name))
    prev_layer = {from_light for from_light, to_lights in connections.items() if len(to_lights) < 4}  # outer layer
    seen = set(prev_layer)
    while len(prev_layer) > 1:  # one light in center
        current_layer = set()
        for light in prev_layer:
            for to_light in connections[light]:
                if to_light not in seen:
                    current_layer.add(to_light)
                    seen.add(to_light)
        prev_layer = current_layer
    return prev_layer.pop()


### Part Two ###


def trace_perimeter(connections, grid):  # mutates grid
    # initialization
    corners = {light for light in connections if len(connections[light]) == 2}
    edges = {light for light in connections if len(connections[light]) == 3}
    current = list(corners)[0]  # start at arbitrary corner
    r, c = 0, 0
    dvs = iter(DIRECTION_VECTORS)  # right -> down -> left -> up
    # traverse perimeter
    for _ in range(4):  # each side
        dr, dc = next(dvs)
        for _ in range(len(grid) - 2):  # len side without corners
            r += dr
            c += dc
            current = {light for light in connections[current] if light in edges}.pop()  # select next
            edges.remove(current)
            grid[r][c] = current
        r += dr
        c += dc
        current = {light for light in connections[current] if light in corners}.pop()  # select next corner
        corners.remove(current)
        grid[r][c] = current


def get_adjacent(r, c, grid):
    size = len(grid)  # square so both sides the same length
    adjacent = {(r + dr, c + dc) for dr, dc in DIRECTION_VECTORS}
    return {(ar, ac) for ar, ac in adjacent if 0 <= ar < size and 0 <= ac < size}


def fill_inner(connections, grid):  # mutates grid
    prev_layer = {(r, c)
                  for r, row in enumerate(grid) for c, light in enumerate(row)
                  if light is not None}  # only corners and edges are filled
    while len(prev_layer) > 1:  # size 1 at center
        next_layer = set()
        for r, c in prev_layer:
            # determine where to put next light
            adjacent = get_adjacent(r, c, grid)
            unfilled = {(ar, ac) for ar, ac in adjacent if grid[ar][ac] is None}
            if not unfilled:
                continue
            assert len(unfilled) == 1
            ar, ac = next(iter(unfilled))  # select single unfilled position
            # determine which light goes there
            light = grid[r][c]
            adjacent_lights = {grid[ar][ac] for ar, ac in adjacent if grid[ar][ac] is not None}
            connected_lights = connections[light]
            lights_not_in_grid = connected_lights - adjacent_lights
            assert len(lights_not_in_grid) == 1
            grid[ar][ac] = next(iter(lights_not_in_grid))  # place only possible light in only empty adjacent position
            next_layer.add((ar, ac))
        prev_layer = next_layer


def get_light_position(grid, target_light):
    for r, row in enumerate(grid):
        for c, light in enumerate(row):
            if light == target_light:
                return r, c
    raise ValueError('Light not in grid.')


def flip(grid):
    new_grid = deepcopy(grid)
    size = len(grid)
    for r, row in enumerate(grid):
        for c, light in enumerate(row):
            new_grid[r][c] = grid[r][size - 1 - c]
    return new_grid


def rotate_clockwise(grid):
    size = len(grid)
    new_grid = deepcopy(grid)
    for r, row in enumerate(grid):
        for c, light in enumerate(row):
            new_grid[c][size - 1 - r] = grid[r][c]
    return new_grid


def correct_orientation(grid, fixed_lights):
    for light_1, light_2 in it.combinations(fixed_lights, r=2):
        light_1_r, light_1_c = fixed_lights[light_1]
        light_2_r, light_2_c = fixed_lights[light_2]
        expected_dr = light_2_r - light_1_r
        expected_dc = light_2_c - light_1_c
        actual_light_1_r, actual_light_1_c = get_light_position(grid, light_1)
        actual_light_2_r, actual_light_2_c = get_light_position(grid, light_2)
        actual_dr = actual_light_2_r - actual_light_1_r
        actual_dc = actual_light_2_c - actual_light_1_c
        if actual_dr != expected_dr or actual_dc != expected_dc:
            return False
    return True


def part_two(file_name, expected_positions, target):
    connections = two_way_connections(parse_input(file_name))
    size = int(len(connections) ** 0.5)
    grid = [[None for _ in range(size)] for _ in range(size)]
    trace_perimeter(connections, grid)  # grid mutated
    fill_inner(connections, grid)  # grid mutated
    for _ in range(2):  # flip grid the second time
        for _ in range(4):  # try each rotation
            grid = rotate_clockwise(grid)
            if correct_orientation(grid, expected_positions):
                anchor_light = next(iter(expected_positions))
                expected_r, expected_c = expected_positions[anchor_light]
                actual_r, actual_c = get_light_position(grid, anchor_light)
                dr = expected_r - actual_r
                dc = expected_c - actual_c
                target_r, target_c = get_light_position(grid, target)
                return target_r + dr, target_c + dc
        grid = flip(grid)
    return None


### Main ###

print(part_one('inputs/d6a.txt'))
print(part_two('inputs/d6a.txt', {1: (47, 30), 2: (29, 59), 3: (56, 35)}, 2026))
