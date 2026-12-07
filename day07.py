instructions = dict()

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
    if 'between' in l:
        instructions[loc_name] = (instr[3], instr[5])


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
        x1, y1 = find_coordinates(ref_loc_1)
        x2, y2 = find_coordinates(ref_loc_2)
        instructions[location] = (x1 + x2) // 2, (y1 + y2) // 2
        return instructions[location]

print(find_coordinates('SHOVEL'))


