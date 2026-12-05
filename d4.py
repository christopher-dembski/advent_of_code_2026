def parse_input(file_name):
    with open(file_name) as f:
        return tuple(f.read().strip().split())


def can_be_printed_with_n_instructions(barcode, n):
    for offset in range(n):
        distinct_symbols = {barcode[i] for i in range(offset, len(barcode), n)}
        distinct_symbols.discard('?')
        if len(distinct_symbols) > 1:
            return False
    return True


def min_instructions(barcode):
    for n in range(1, len(barcode)):
        if can_be_printed_with_n_instructions(barcode, n):
            return n
    return len(barcode)


def part_one(file_name):
    barcodes = parse_input(file_name)
    return sum(min_instructions(barcode) for barcode in barcodes)


def part_two(file_name):
    barcode_components = parse_input(file_name)
    barcode = ''.join(barcode_components)
    return min_instructions(barcode)


print(part_one('inputs/d4a.txt'))
print(part_two('inputs/d4a.txt'))
