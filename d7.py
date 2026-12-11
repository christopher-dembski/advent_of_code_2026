from dataclasses import dataclass
from typing import Literal
import re


@dataclass(frozen=True)
class Hint:
    type: Literal['at', 'from', 'between']
    x: int | None = None
    y: int | None = None
    loc_1: str | None = None
    loc_2: str | None = None
    loc_3: str | None = None


def parse_input(file_name):
    with open(file_name) as f:
        return tuple(parse_hint(line) for line in f.read().strip().split('\n'))


def parse_hint(line):
    parts = re.split(r'\s|,', line)
    loc_1 = parts[0]
    if 'at' in parts:
        x, y = int(parts[3]), int(parts[4])
        return Hint(type='at', x=x, y=y, loc_1=loc_1)
    if 'from' in parts:
        x, y = int(parts[2]), int(parts[3])
        return Hint(type='from', x=x, y=y, loc_1=loc_1, loc_2=parts[5])
    if 'between' in parts:
        return Hint(type='between', loc_1=loc_1, loc_2=parts[3], loc_3=parts[5])
    raise ValueError('Line does not represent a location.')


def solve(file_name, part):
    target = 'SHOVEL' if part == 1 else 'X'
    hints = parse_input(file_name)
    locations = {hint.loc_1: (hint.x, hint.y) for hint in hints if hint.type == 'at'}
    while target not in locations:
        known_last_iteration = len(locations)
        for hint in hints:
            if hint.type == 'at':  # already know location
                continue
            elif hint.type == 'from':  # can find location if you know the other one
                if hint.loc_1 in locations and hint.loc_2 not in locations:
                    ref_x, ref_y = locations[hint.loc_1]
                    locations[hint.loc_2] = (ref_x - hint.x, ref_y - hint.y)
                elif hint.loc_2 in locations and hint.loc_1 not in locations:
                    ref_x, ref_y = locations[hint.loc_2]
                    locations[hint.loc_1] = (ref_x + hint.x, ref_y + hint.y)
            elif hint.type == 'between':  # can find location if you know the other two
                if hint.loc_1 in locations and hint.loc_2 in locations and hint.loc_3 not in locations:
                    ref_x1, ref_y1 = locations[hint.loc_1]
                    ref_x2, ref_y2 = locations[hint.loc_2]
                    locations[hint.loc_3] = (2 * ref_x1) - ref_x2, (2 * ref_y1) - ref_y2
                elif hint.loc_1 in locations and hint.loc_3 in locations and hint.loc_2 not in locations:
                    ref_x1, ref_y1 = locations[hint.loc_1]
                    ref_x3, ref_y3 = locations[hint.loc_3]
                    locations[hint.loc_2] = (2 * ref_x1) - ref_x3, (2 * ref_y1) - ref_y3
                elif hint.loc_2 in locations and hint.loc_3 in locations and hint.loc_1 not in locations:
                    ref_x2, ref_y2 = locations[hint.loc_2]
                    ref_x3, ref_y3 = locations[hint.loc_3]
                    locations[hint.loc_1] = ((ref_x2 + ref_x3) // 2, (ref_y2 + ref_y3) // 2)
        # Fails for Part 2
        assert len(locations) != known_last_iteration, f'Cannot make any more progress. Locations: {len(locations)}'
    return locations[target]


print(solve('inputs/d7a.txt', part=1))
