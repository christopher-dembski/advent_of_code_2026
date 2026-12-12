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
        if (comparison_operator == '>' and acc < comparison_value) or \
                (comparison_operator == '<' and acc > comparison_value):
            continue
        op_function = add if operator == '+' else sub
        left_op_value = acc if left_operand == 'acc' else left_operand
        right_op_value = acc if right_operand == 'acc' else right_operand
        acc = op_function(left_op_value, right_op_value)
    return acc


def get_prev_acc(left_operand, operator, right_operand, target_acc):
    if left_operand == 'acc':
        if operator == '+':
            return target_acc - right_operand
        else:  # operator == '-'
            return target_acc + right_operand
    else:  # right_operand == 'acc'
        if operator == '+':
            return target_acc - left_operand
        else:  # operator == '-'
            return left_operand - target_acc


def part_two(file_name):
    program = parse_input(file_name)
    target_accs = {2026}
    for left_operand, operator, right_operand, comparison_operator, comparison_value in reversed(program):
        new_targets = set()
        if not comparison_operator:
            for target_acc in target_accs:
                prev_acc = get_prev_acc(left_operand, operator, right_operand, target_acc)
                new_targets.add(prev_acc)
        else:  # comparison
            for target_acc in target_accs:
                # operation not executed
                if comparison_operator == '>' and target_acc <= comparison_value:
                    new_targets.add(target_acc)
                if comparison_operator == '<' and target_acc >= comparison_value:
                    new_targets.add(target_acc)
                # operation executed
                prev_acc = get_prev_acc(left_operand, operator, right_operand, target_acc)
                if (comparison_operator == '>' and prev_acc > comparison_value) or \
                        (comparison_operator == '<' and prev_acc < comparison_value):
                    new_targets.add(prev_acc)
        target_accs = new_targets
    return len(target_accs)


print(part_one('inputs/d11a.txt'))
print(part_two('inputs/d11e1.txt'))  # works for example input but too slow for actual input
