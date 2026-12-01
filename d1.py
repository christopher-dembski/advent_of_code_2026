from collections import Counter
from functools import reduce
from operator import mul


def parse_input(file_name):
    with open(file_name) as file:
        return tuple(int(line) for line in file.read().strip().split())


def part_one(file_name):
    ids = parse_input(file_name)
    counts = Counter(ids)
    most_common_ids = (identifier for identifier, count in counts.most_common(3))
    return reduce(mul, most_common_ids)


print(part_one('inputs/d1a.txt'))
