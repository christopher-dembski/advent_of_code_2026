import networkx as nx
from functools import reduce
from operator import mul

DIRECTION_VECTORS = ((-1, 0), (0, 1), (1, 0), (0, -1))


def parse_input(file_name):
    def parse_region(region):
        return tuple(tuple(line) for line in region.split('\n'))

    with open(file_name) as f:
        regions = f.read().strip().split('\n\n')
        return tuple(parse_region(region) for region in regions)


def adjacent(r, c, region):
    return tuple((r + dr, c + dc) for dr, dc in DIRECTION_VECTORS
                 if 0 <= r + dr < len(region) and 0 <= c + dc < len(region[0]))


def build_path_graph(region) -> nx.Graph:
    g = nx.Graph()
    for r, row in enumerate(region):
        for c, char in enumerate(row):
            if char in ('.', '@', 'S'):
                g.add_node((r, c))
                edges = (((r, c), (ar, ac)) for ar, ac in adjacent(r, c, region) if region[ar][ac] in ('.', '@', 'S'))
                g.add_edges_from(edges)
    return g


def instructions_for_region(region):
    robots = tuple((r, c) for r, row in enumerate(region) for c, char in enumerate(row) if char == '@')
    shelters = tuple((r, c) for r, row in enumerate(region) for c, char in enumerate(row) if char == 'S')
    g = build_path_graph(region)
    return sum(len(nx.shortest_path(g, robot, shelter)) - 1 for robot in robots for shelter in shelters
               if nx.has_path(g, robot, shelter))


def part_one(file_name):
    regions = parse_input(file_name)
    return reduce(mul, (instructions_for_region(region) for region in regions))


print(part_one('inputs/d10a.txt'))
