from collections import deque

with open('input/02.txt') as f:
    instructions = [line.rstrip() for line in f][0]


def travel(travel_instr):
    waypoints = deque('roygbv')
    distance_travelled = 0
    for instruction in travel_instr:
        while True:
            waypoints.rotate(-1)
            distance_travelled += 1
            if waypoints[0] == instruction:
                break
    return distance_travelled


# For part 2, the longest path will always be all the Rs, then go to the "previous"
# letter which in this case is V, then the Bs, etc. So we're going backwards through
# the waypoint list. So I'm going to count how many there are of each letter then
# recreate the instructions.
wp_reordered = 'rvbgyo'
instructions_reordered = ''

for waypoint in wp_reordered:
    waypoint_count = instructions.count(waypoint)
    instructions_reordered += waypoint * waypoint_count

print(f"Part 1: {travel(instructions)}")
print(f"Part 2: {travel(instructions_reordered)}")
