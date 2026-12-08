from copy import deepcopy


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


print(part_one('inputs/d6a.txt'))
