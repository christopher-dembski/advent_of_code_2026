import re


def parse_input(file_name):
    with open(file_name) as f:
        return tuple(button.removeprefix('[').removesuffix(']') for button in f.read().strip().split())


### Operations ###


def append(a):
    return lambda prev: 10 * prev + a


def multiply(a):
    return lambda prev: prev * a


def floor_division(a):
    return lambda prev: prev // a


def replace(a, b):
    return lambda prev: int(str(prev).replace(str(a), str(b)))


def octal():
    return lambda prev: int(oct(prev).removeprefix('0o'))


def backspace():
    return lambda prev: prev // 10


OPERATOR_MAP = {'append': append, '*': multiply, '/': floor_division, '->': replace, 'oct': octal, 'bksp': backspace, }


def parse_operation(button_description):
    operands = tuple(map(int, re.findall('[0-9]', button_description)))
    operators = re.findall('[^0-9]+', button_description)
    operator = operators[0] if operators else 'append'
    return OPERATOR_MAP[operator](*operands)


### Solution ###

def reachable_numbers_part_one(operations, max_button_presses=3):
    reachable = set()
    reachable_last_iteration = {0}
    for press in range(max_button_presses):
        reachable_this_iteration = {op(n) for n in reachable_last_iteration for op in operations}
        reachable.update(reachable_this_iteration)
        reachable_last_iteration = reachable_this_iteration
    return reachable


def reachable_number_part_two(operations, maximum=9999):
    reachable = {0}
    unexplored = {0}
    while unexplored:
        n = unexplored.pop()
        for op in operations:
            result = op(n)
            if result not in reachable and result <= maximum:
                reachable.add(result)
                unexplored.add(result)

    return reachable


def solve(file_name, part):
    button_descriptions = parse_input(file_name)
    operations = tuple(parse_operation(button_description) for button_description in button_descriptions)
    return sum(reachable_numbers_part_one(operations) if part == 1 else reachable_number_part_two(operations))


print(solve('inputs/d5a.txt', part=1))
print(solve('inputs/d5a.txt', part=2))
