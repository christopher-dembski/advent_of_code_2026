from collections import Counter
from functools import reduce
from operator import mul


def parse_input(file_name):
    with open(file_name) as file:
        return tuple(int(line) for line in file.read().strip().split())


def solve(file_name, part):
    ids = parse_input(file_name)
    counts = Counter(ids)
    # Part 1: Most Common -> Least Common
    # Part 2: Least Common -> Most Common
    sorted_ids = sorted(counts, key=lambda identifier: counts[identifier], reverse=part==1)
    return reduce(mul, sorted_ids[:3])


print(solve('inputs/d1a.txt', part=1))
print(solve('inputs/d1a.txt', part=2))
