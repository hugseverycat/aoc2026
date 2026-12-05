with open('input/04.txt') as f:
    barcodes = [line.rstrip() for line in f]


def check_match(instruction: str, barcode: str):
    # instruction will be a string of ?
    instruction = list(instruction)  # turn into a list so we can manipulate it more easily

    # going to check the instruction against the barcode character by character
    # we will use mod for the instruction index since the instruction can repeat and will almost
    # always be shorter than the barcode
    for i, bar in enumerate(barcode):
        # There are 3 situations where the instruction might match: either instruction and barcode
        # match exactly, or either instruction or barcode is a ?
        if bar == instruction[i % len(instruction)]:
            # If the instruction and the barcode match exactly, so far so good
            continue
        if bar == '?':
            # If the barcode is unknown, we don't care what the instruction is, so far so good
            continue
        if instruction[i % len(instruction)] == '?':
            # If the barcode is known but the instruction isn't, then place the known color
            # into the instruction at this location and continue checking
            instruction[i % len(instruction)] = bar
            continue
        # If we get here, then the instruction has failed and we will return false
        return False
    # If we get here, then the instruction matches the whole barcode
    return True


def calculate_instruction_length(barcode):
    # We will create longer and longer ? instructions until we find one that matches
    this_instruction = '?'
    while True:
        if check_match(this_instruction, barcode):
            return len(this_instruction)
        this_instruction += '?'


length_counter = 0
long_barcode = ''
for this_barcode in barcodes:
    test_instruction = '?'
    length_counter += calculate_instruction_length(this_barcode)
    long_barcode += this_barcode

print(f"Part 1: {length_counter}")
print(f"Part 2: {calculate_instruction_length(long_barcode)}")
