from dataclasses import dataclass
from functools import cache
from typing import Literal
import re


@dataclass(frozen=True)
class Location:
    id: str
    reference_type: Literal['at', 'from', 'between']
    x: int | None = None
    y: int | None = None
    reference_location_1: str | None = None
    reference_location_2: str | None = None


def parse_input(file_name):
    with open(file_name) as f:
        locations = (parse_location(line) for line in f.read().strip().split('\n'))
        return {location.id: location for location in locations}


def parse_location(line):
    parts = re.split(r'\s|,', line)
    identifier = parts[0]
    if 'at' in parts:
        x, y = int(parts[3]), int(parts[4])
        return Location(id=identifier, reference_type='at', x=x, y=y)
    if 'from' in parts:
        x, y = int(parts[2]), int(parts[3])
        return Location(id=identifier, reference_type='from', x=x, y=y, reference_location_1=parts[5])
    if 'between' in parts:
        return Location(id=identifier, reference_type='between', reference_location_1=parts[3],
                        reference_location_2=parts[5])
    raise ValueError('Line does not represent a location.')


def part_one(file_name):
    @cache
    def find(identifier):
        location = locations[identifier]
        match location.reference_type:
            case 'at':
                return location.x, location.y
            case 'from':
                reference_x, reference_y = find(location.reference_location_1)
                return location.x + reference_x, location.y + reference_y
            case 'between':
                reference_x_1, reference_y_1 = find(location.reference_location_1)
                reference_x_2, reference_y_2 = find(location.reference_location_2)
                return (reference_x_1 + reference_x_2) // 2, (reference_y_1 + reference_y_2) // 2

    locations = parse_input(file_name)
    return find('SHOVEL')


print(part_one('inputs/d7a.txt'))
