from collections import defaultdict

instructions = dict()
betweens = defaultdict(set)

with open('input/07.txt') as f:
    location_instructions = [line.rstrip() for line in f]

for l in location_instructions:
    instr = l.split(' ')
    loc_name = instr[0]
    if 'is at' in l:
        x, y = [int(i) for i in instr[-1].split(',')]
        instructions[loc_name] = (x, y)
        continue
    if 'from' in l:
        from_loc = instr[-1]
        x, y = instr[2].split(',')
        instructions[loc_name] = (f"{from_loc},{x}", f"{from_loc},{y}")
        if from_loc not in instructions:
            instructions[from_loc] = (f"{loc_name},{str(int(x) * -1)}", f"{loc_name},{str(int(y) * -1)}")
    if 'between' in l:
        instructions[loc_name] = (instr[3], instr[5])
        betweens[loc_name].add(instr[3])
        betweens[loc_name].add(instr[5])
        betweens[instr[3]].add(loc_name)
        betweens[instr[5]].add(loc_name)


def find_coordinates(location):
    try:
        lx, ly = instructions[location]
    except TypeError:
        print(f"location: {location}; location instructions: {instructions[location]}")
        raise
    if type(lx) is int and type(ly) is int:
        return instructions[location]
    if ',' in lx:
        dx = int(lx.split(',')[1])
        dy = int(ly.split(',')[1])
        ref_loc = lx.split(',')[0]
        ix, iy = find_coordinates(ref_loc)
        instructions[location] = (int(ix) + dx, int(iy) + dy)
        return instructions[location]
    else:
        ref_loc_1, ref_loc_2 = lx, ly
        between_test = between_extended(location, ref_loc_1, ref_loc_2)
        if between_test:
            return between_test
        else:
            x1, y1 = find_coordinates(ref_loc_1)
            x2, y2 = find_coordinates(ref_loc_2)
            instructions[location] = (x1 + x2) // 2, (y1 + y2) // 2
            return instructions[location]


def between_extended(target, between1, between2):
    # Looking for the specific edge case where A (the target) is between X and Y, which are
    # between Q and A, and A and R respectively.
    # If we know Q and R, then A should be between them
    # Q <> X <> A <> Y <> R
    """
    A: ('X', 'Y') <- target
X: ('Q', 'A') <- between1
Y: ('A', 'R') <- between 2
Q: (0, 0)
R: (4, 0)
    """
    b1x, b1y = instructions[between1]  # X
    b2x, b2y = instructions[between2]  # Y
    # X and Y must both also have "between something and something" instructions
    if ',' in f"{b1x}{b2x}{b1y}{b2y}":
        #print(f"{between1} or {between2} have commas")
        return False
    if not all(isinstance(l, str) for l in [b1x, b2x, b1y, b2y]):
        #print(f"{between1} or {between2} are all strings")
        return False
    # X and Y must have A as one of their betweens
    if target not in (b1x, b1y) and target not in (b2x, b2y):
        #print(f"{between1} or {between2} aren't between {target} and something else")
        return False

    # If we get here, then we know that A is between Q and R.
    # Get Q and R
    qx = qy = rx = ry = None
    for b in [b1x, b1y]:
        if b != target:
            q = b
            qx, qy = instructions[b]
            break
    for b in [b2x, b2y]:
        if b != target:
            r = b
            rx, ry = instructions[b]
            break
    if None in (qx, qy, rx, ry):  # Make sure nothing has gone wrong
        print(f"Unexpectedly found None when expanding neighbors of {target}")
        print(f"target: {target}; x = {between1}; y = {between2}; q = {q}, r = {r}")
        print(f"qx, qy, rx, ry = {(qx, qy, rx, ry)}")
        return False
    # We don't know the location of Q or R, let's abort
    if any(isinstance(l, str) for l in [qx, qy, rx, ry]):
        return False

    # If we get here, then Q and R can solve for A. Finally, let's return it
    print(f"Used between_extended to find location of {target}")
    return ((qx + rx) // 2, (qy + ry) // 2)





#print(find_coordinates('SHOVEL'))
print(find_coordinates('X'))
"""for i in instructions:
    print(f"{i}: {instructions[i]}")"""
#print(find_coordinates('A'))

#print(between_extended('A', 'X', 'Y'))

