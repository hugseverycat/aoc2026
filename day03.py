with open('input/03.txt') as f:
    lines = [line.rstrip() for line in f]

tree_locations = set()
for row_index, forest_column in enumerate(lines):
    for col_index, forest_square in enumerate(forest_column):
        if forest_square == '#':
            tree_locations.add((col_index, row_index))


def count_squares(tree_loc, tree_list):
    # Given a tree at location x, y, we will check the rest of the trees and discard any tree that
    # is not in the same row or is to the left. Then we will calculate the distance between those 2
    # trees on the y axis and that will be the size of the square. We can then determine where the other
    # 2 corners must be, so we will check them.
    square_count = 0
    x, y = tree_loc
    for tx, ty in tree_list:
        if ty == y and tx > x:
            square_size = tx - x
            if (x, y + square_size) in tree_list and (tx, y + square_size) in tree_list:
                square_count += 1
    return square_count


def count_rotated_squares(tree_loc, tree_list):
    # Given a tree at location x, y we will check the rest of the trees and discard any tree that
    # is above or to the left. When we find a tree we have a potential square. We'll call that tree
    # corner 2. We will check its x and y offset (dx, dy) from corner 1 and then use that to figure out
    # where the other 2 corners must be. The next clock-wise corner, corner3 , should be at
    # (c2x - dy, c2y + dx). Corner 4 must be at (c3x - dx, c3y - dy).
    x, y = tree_loc
    square_count = 0
    for tx, ty in tree_list:
        if tx > x and ty > y:
            dx = tx - x
            dy = ty - y
            c3x, c3y = (tx - dy, ty + dx)
            c4x, c4y = (c3x - dx, c3y - dy)
            if (c3x, c3y) in tree_list and (c4x, c4y) in tree_list:
                square_count += 1
    return square_count


total_squares = 0
for this_tree in tree_locations:
    total_squares += count_squares(this_tree, tree_locations)
    total_squares += count_rotated_squares(this_tree, tree_locations)

print(f"Part 2: {total_squares}")
