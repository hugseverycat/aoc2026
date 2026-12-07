from collections import defaultdict

with open('input/06.txt') as f:
    instruction_manual = [line.rstrip() for line in f]
    # 746-1577,193,996,916

lights = defaultdict(set)

for this_instruction in instruction_manual:
    this_light, connections = this_instruction.split('-')
    connections = set(connections.split(','))
    lights[this_light].update(connections)
    for this_connection in connections:
        lights[this_connection].add(this_light)

visited = dict()
light_map = dict()


def get_unvisited_connections(light_id):
    unvisited = []
    for connected_light in lights[light_id]:
        if connected_light not in visited:
            unvisited.append(connected_light)
    return unvisited


# Find a corner, map it to (0,0)
for this_light in lights:
    if len(lights[this_light]) > 2:
        continue
    first_corner = this_light
    visited[first_corner] = (0, 0)
    light_map[(0, 0)] = first_corner
    break
current_light = next(iter(lights[first_corner]))
x, y = (1, 0)

current_row = [first_corner]

# Get the rest of this first row
while True:
    # Mark this light as visited and map it
    visited[current_light] = (x, y)
    light_map[(x, y)] = current_light
    current_row.append(current_light)

    # Get all its unvisited connected lights
    unvisited_lights = get_unvisited_connections(current_light)
    if len(unvisited_lights) == 1:  # We've reached a corner
        break
    # If we get here, we are still in the middle of a row
    # Find the next light in the row, which should have fewer than 3 unvisited lights
    for this_light in unvisited_lights:
        next_unvisited = get_unvisited_connections(this_light)
        if len(next_unvisited) < 3:  # This is the one we want
            current_light = this_light
            x += 1
            break


midpoint = len(current_row) // 2

def map_new_row(previous_row: list, cy):
    nx, ny = (0, cy + 1)
    new_row = []
    for p_row_light in previous_row:
        try:
            c_light = get_unvisited_connections(p_row_light)[0]
        except IndexError:
            # If there are no more unvisited nodes then we are done
            return False
        light_map[(nx, ny)] = c_light
        visited[c_light] = (nx, ny)
        new_row.append(c_light)
        nx += 1
    return new_row


while current_row:
    current_row = map_new_row(current_row, y)
    y += 1
print(f"Part 1: {light_map[(midpoint,midpoint)]}")

