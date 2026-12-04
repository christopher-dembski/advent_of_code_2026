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


def part_one(file_name):
    grid = parse_input(file_name)
    return sum(all(grid[r][c] == '#' for r, c in square) for square in all_squares(grid))


print(part_one('inputs/d3a.txt'))
