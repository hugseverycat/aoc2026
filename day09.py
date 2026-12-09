with open('input/09.txt') as f:
    puzzle_input = [line.rstrip() for line in f]

mainboard = dict()
trace_queue = []
for y, puzzle_line in enumerate(puzzle_input):
    for x, p_char in enumerate(puzzle_line):
        mainboard[(x, y)] = p_char
        if p_char == '.':
            trace_queue.append((x, y))


def display_mainboard():
    dx = 0
    dy = 0
    while True:
        row_print = ''
        while True:
            if (dx, dy) not in mainboard:
                print(row_print)
                dx = 0
                dy += 1
                break
            row_print += mainboard[(dx, dy)]
            dx += 1
        if (dx, dy) not in mainboard:
            break


def deduce(cx, cy):
    neighbors = []
    north, west, south, east = [(cx, cy - 1), (cx - 1, cy), (cx, cy + 1), (cx + 1, cy)]
    # North, West, South, East
    for direction in [north, south, west, east]:
        nx, ny = direction
        if (nx, ny) in mainboard:
            neighbors.append((nx, ny))
        else:
            mainboard[(nx, ny)] = '#'
    if (cx, cy) not in mainboard:
        return False
    # F, 7, J, L, ., #, |, -
    if mainboard[(cx, cy)] != '.':
        return False

    # If we are heading this direction, we can visit these shapes, no damaged ones though
    strict_south_shapes = ['J', 'L', '|']
    strict_east_shapes = ['7', 'J', '-']
    strict_west_shapes = ['F', 'L', '-']
    strict_north_shapes = ['F', '7', '|']

    # If we are heading in this direction, we can visit traces with these shapes (adding damaged)
    south_shapes = strict_south_shapes + ['.']
    east_shapes = strict_east_shapes + ['.']
    west_shapes = strict_west_shapes + ['.']
    north_shapes = strict_north_shapes + ['.']

    # If we are at a location and two directions are blocked, return the shape that
    # sends us in the other 2 directions
    # F: west, north blocked
    if mainboard[west] not in west_shapes and mainboard[north] not in north_shapes:
        return 'F'
    # 7: east, north blocked
    if mainboard[east] not in east_shapes and mainboard[north] not in north_shapes:
        return '7'
    # J: south, east blocked
    if mainboard[east] not in east_shapes and mainboard[south] not in south_shapes:
        return 'J'
    # L: south, west blocked
    if mainboard[west] not in west_shapes and mainboard[south] not in south_shapes:
        return 'L'
    # |: east, west blocked
    if mainboard[east] not in east_shapes and mainboard[west] not in west_shapes:
        return '|'
    # -: north, south blocked
    if mainboard[north] not in north_shapes and mainboard[south] not in south_shapes:
        return '-'

    # If we are at a location and we have connections coming in from two directions, put in the
    # trace shape that fits.
    # F: south, east incoming
    if mainboard[south] in strict_south_shapes and mainboard[east] in strict_east_shapes:
        return 'F'
    # J: north, west incoming
    if mainboard[north] in strict_north_shapes and mainboard[west] in strict_west_shapes:
        return 'J'
    # L: north, east incoming
    if mainboard[north] in strict_north_shapes and mainboard[east] in strict_east_shapes:
        return 'L'
    # 7: south, west incoming
    if mainboard[south] in strict_south_shapes and mainboard[west] in strict_west_shapes:
        return '7'
    # |: north, south incoming
    if mainboard[south] in strict_south_shapes and mainboard[north] in strict_north_shapes:
        return '|'
    # -: east, west incoming
    if mainboard[east] in strict_east_shapes and mainboard[west] in strict_west_shapes:
        return '-'

    return False


def calculate_print_time():
    print_costs = {
        '|': 2,
        '-': 3,
        'F': 5,
        '7': 7,
        'L': 11,
        'J': 13
    }
    total_print_cost = 0
    for trace in mainboard:
        if mainboard[trace] in ['.', '#']:
            continue
        tx, ty = trace
        position_factor = 1 + ty + 1000 * tx
        total_print_cost += print_costs[mainboard[trace]] * position_factor
    return total_print_cost


while True:
    queue_start_length = len(trace_queue)
    new_queue = []
    while trace_queue:
        this_trace = trace_queue.pop()
        x, y = this_trace
        trace_shape = deduce(x, y)
        if trace_shape:
            mainboard[this_trace] = trace_shape
        else:
            new_queue.append(this_trace)
    if queue_start_length == len(new_queue):
        break
    for queue_item in new_queue:
        trace_queue.append(queue_item)

#display_mainboard()
print(calculate_print_time())
