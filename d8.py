import re


def parse_input(file_name):
    with open(file_name) as f:
        line_1, line_2, line_3 = f.read().strip().split('\n')
    delimiter = ': '
    seed = re.split(delimiter, line_1)[1]
    password_start = int(re.split(delimiter, line_2)[1])
    password_length = int(re.split(delimiter, line_3)[1])
    return seed, password_start, password_length


def part_one(file_name):
    seed, password_start, password_length = parse_input(file_name)
    n = 1
    while len(seed) < password_start + password_length:
        seed += ''.join(reversed(seed[n - 1:n - 1 + n]))
        n += 1
    return seed[password_start - 1:password_start - 1 + password_length]


print(part_one('inputs/d8a.txt'))
