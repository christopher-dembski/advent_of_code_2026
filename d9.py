BASE_PRINT_TIMES = {'|': 2, '-': 3, 'F': 5, '7': 7, 'L': 11, 'J': 13}
INFER_CHAR_CONNECTIONS = {frozenset('NS'): '|', frozenset('EW'): '-', frozenset('SE'): 'F',
                          frozenset('SW'): '7', frozenset('NE'): 'L', frozenset('NW'): 'J'}
INFER_CHAR_BLOCKED_CONNECTIONS = {frozenset('NS'): '-', frozenset('EW'): '|', frozenset('SE'): 'J',
                                  frozenset('SW'): 'L', frozenset('NE'): '7', frozenset('NW'): 'F'}


def parse_input(file_name):
    with open(file_name) as f:
        return tuple(map(tuple, f.read().strip().split()))


def print_grid(grid):
    print('\n'.join(''.join(row) for row in grid), end='\n\n')


def get_adjactent(grid, r, c):
    adjacent = ((r - 1, c), (r, c + 1), (r + 1, c), (r, c - 1))
    return tuple((r, c) for r, c in adjacent if in_grid(grid, r, c))


def in_grid(grid, r, c):
    return 0 <= r < len(grid) and 0 <= c < len(grid[0])


def get_connections(grid, r, c):
    connections = set()
    if in_grid(grid, r - 1, c) and grid[r - 1][c] in '|7F':
        connections.add('N')
    if in_grid(grid, r, c + 1) and grid[r][c + 1] in '-7J':
        connections.add('E')
    if in_grid(grid, r + 1, c) and grid[r + 1][c] in '|LJ':
        connections.add('S')
    if in_grid(grid, r, c - 1) and grid[r][c - 1] in '-LF':
        connections.add('W')
    return frozenset(connections)


def get_blocked_connections(grid, r, c):
    blocked_connections = set()
    if not in_grid(grid, r - 1, c) or grid[r - 1][c] in '#-LJ':
        blocked_connections.add('N')
    if not in_grid(grid, r, c + 1) or grid[r][c + 1] in '#|FL':
        blocked_connections.add('E')
    if not in_grid(grid, r + 1, c) or grid[r + 1][c] in '#-F7':
        blocked_connections.add('S')
    if not in_grid(grid, r, c - 1) or grid[r][c - 1] in '#|7J':
        blocked_connections.add('W')
    return frozenset(blocked_connections)


def infer(grid, r, c):
    connections = get_connections(grid, r, c)
    if connections in INFER_CHAR_CONNECTIONS:
        return INFER_CHAR_CONNECTIONS[connections]
    blocked_connections = get_blocked_connections(grid, r, c)
    if blocked_connections in INFER_CHAR_BLOCKED_CONNECTIONS:
        return INFER_CHAR_BLOCKED_CONNECTIONS[blocked_connections]
    return None


def fill_grid(grid):
    grid = [[char for char in row] for row in grid]
    positions = {(r, c) for r in range(len(grid)) for c in range(len(grid[0]))}
    while positions:
        r, c = positions.pop()
        char = grid[r][c]
        if char != '.':
            continue
        inferred = infer(grid, r, c)
        if inferred:
            grid[r][c] = inferred
            positions.update(get_adjactent(grid, r, c))
    return grid


def calculate_microseconds(grid):
    total = 0
    for r, row in enumerate(grid):
        for c, char in enumerate(row):
            if char not in BASE_PRINT_TIMES:
                continue
            base = BASE_PRINT_TIMES[char]
            position_factor = 1 + r + (c * 1000)
            total += base * position_factor
    return total


def part_one(file_name):
    grid = parse_input(file_name)
    grid = fill_grid(grid)
    return calculate_microseconds(grid)


print(part_one('inputs/d9a.txt'))
