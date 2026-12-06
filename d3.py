import itertools as it


def parse_input(file_name):
    with open(file_name) as f:
        return tuple(tuple(line) for line in f.read().strip().split('\n'))


def all_squares(grid):
    num_rows = len(grid)
    num_cols = len(grid[0])
    for top_left_r in range(num_rows - 1):
        for top_left_c in range(num_cols - 1):
            for delta in range(1, min(num_rows - top_left_r, num_cols - top_left_c)):
                # top_left, top_right, bottom_right, bottom_left
                yield ((top_left_r, top_left_c),
                       (top_left_r, top_left_c + delta),
                       (top_left_r + delta, top_left_c + delta),
                       (top_left_r + delta, top_left_c))


def square_with_edge(edge, trees):
    edge_start, edge_end = sorted(edge)
    (start_r, start_c), (end_r, end_c) = edge_start, edge_end
    dr = end_r - start_r
    dc = end_c - start_c
    third_point = (start_r - dc, start_c + dr)
    fourth_point = (end_r - dc, end_c + dr)
    if third_point in trees and fourth_point in trees:
        return frozenset((edge_start, edge_end, third_point, fourth_point))
    return None


def part_one(file_name):
    grid = parse_input(file_name)
    return sum(all(grid[r][c] == '#' for r, c in square) for square in all_squares(grid))


def part_two(file_name):
    grid = parse_input(file_name)
    trees = {(r, c) for r, row in enumerate(grid) for c, value in enumerate(row) if value == '#'}
    pairs = it.combinations(trees, 2)
    squares = set()
    for pair in pairs:
        square = square_with_edge(pair, trees)
        if square is not None:
            squares.add(square)
    return len(squares)


print(part_one('inputs/d3a.txt'))
print(part_two('inputs/d3a.txt'))
