from collections import deque

with open('input/10.txt') as f:
    puzzle_input = [line.rstrip() for line in f]

regions = []
new_region = {}
x, y = (0, 0)
for this_line in puzzle_input:
    x = 0
    if this_line == '':
        x, y = (0, 0)
        temp_region = new_region.copy()
        regions.append(temp_region)
        new_region = dict()
        continue
    for this_char in this_line:
        new_region[(x, y)] = this_char
        x += 1
    y += 1
regions.append(new_region)

for this_region in regions:
    robots = []
    shelters = []
    paths = []
    for x, y in this_region:
        if this_region[(x, y)] == '.':
            paths.append((x, y))
        elif this_region[(x, y)] == '@':
            paths.append((x, y))
            robots.append((x, y))
        elif this_region[(x, y)] == 'S':
            paths.append((x, y))
            shelters.append(((x, y)))
    this_region['robots'] = robots.copy()
    this_region['shelters'] = shelters.copy()
    this_region['paths'] = paths.copy()


def build_paths(robot, region):
    rx, ry = robot
    frontier = deque()
    came_from = dict()
    frontier.append((rx, ry))
    came_from[(rx, ry)] = None

    while frontier:
        (cx, cy) = frontier.popleft()
        for (dx, dy) in [(1, 0), (0, 1), (-1, 0), (0, -1)]:
            neighbor = (cx + dx, cy + dy)
            if neighbor in region['paths'] and neighbor not in came_from:
                frontier.append(neighbor)
                came_from[neighbor] = (cx, cy)
    return came_from.copy()


def find_shortest_path(robot, shelter, path_map):
    shortest_path = []
    current = shelter
    while current != robot:
        shortest_path.append(current)
        try:
            current = path_map[current]
        except KeyError:
            return None
    return shortest_path


path_product = 1
for this_region in regions:
    robot_path_maps = []
    path_sum = 0
    for this_robot in this_region['robots']:
        this_robot_path_map = build_paths(this_robot, this_region)
        for this_shelter in this_region['shelters']:
            new_shelter_path = find_shortest_path(this_robot, this_shelter, this_robot_path_map)
            if new_shelter_path is not None:
                path_sum += len(new_shelter_path)
                break
    path_product *= path_sum
print(f"Part 1: {path_product}")


