from operator import add, sub


def parse_input(file_name):
    with open(file_name) as f:
        lines = f.read().strip().split('\n')
    instructions = []
    for line in lines:
        parts = line.split()
        left_operand = parts[2] if parts[2] == 'acc' else int(parts[2])
        operator = parts[3]
        right_operand = parts[4] if parts[4] == 'acc' else int(parts[4])
        comparison_operator, comparison_value = (parts[-2], int(parts[-1])) if 'if' in parts else (None, None)
        instructions.append((left_operand, operator, right_operand, comparison_operator, comparison_value))
    return tuple(instructions)


def part_one(file_name):
    program = parse_input(file_name)
    acc = 2026
    for left_operand, operator, right_operand, comparison_operator, comparison_value in program:
        if comparison_operator == '>' and acc < comparison_value:
            continue
        if comparison_operator == '<' and acc > comparison_value:
            continue
        op_function = add if operator == '+' else sub
        left_op_value = acc if left_operand == 'acc' else left_operand
        right_op_value = acc if right_operand == 'acc' else right_operand
        acc = op_function(left_op_value, right_op_value)
    return acc


print(part_one('inputs/d11a.txt'))
