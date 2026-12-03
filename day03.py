with open('input/03.txt') as f:
    lines = [line.rstrip() for line in f]

tree_locations = []
map_size = len(lines)
for row_index, forest_column in enumerate(lines):
    for col_index, forest_square in enumerate(forest_column):
        if forest_square == '#':
            tree_locations.append((col_index, row_index))


def count_squares(tree_loc, tree_list, m_size):
    # Given a tree at location tx, ty, we will check the rest of the row for additional trees
    # When we find a tree, we have a potential square. We will check the size of that square
    # and then check to see if there's a tree in the other two corners
    tx, ty = tree_loc
    square_count = 0
    for y in range(ty + 1, m_size):
        if (tx, y) in tree_list:
            square_size = y - ty
            if (tx + square_size, ty) in tree_list and (tx + square_size, y) in tree_list:
                square_count += 1
    return square_count


def count_rotated_squares(tree_loc, tree_list, m_size):
    # Given a tree at location tx, ty we will check the rest of the row and columns (ignoring
    # trees that are above and to the left of our tree) for additional trees. When we find a tree
    # we have a potential square. We'll call that tree corner2. We will check its x and y offset
    # from corner 1 and then use that to figure out where the other 2 corners must be. The next
    # clock-wise corner, corner3, should be at x = xc2 - y offset and y = yc2 + x offset
    # xc4 = xc3 - x offset, yc3 - y offset
    tx, ty = tree_loc
    square_count = 0
    for y in range(ty + 1, m_size):
        for x in range(tx + 1, m_size):
            if (x, y) in tree_list:
                dx = x - tx
                dy = y - ty
                c3x, c3y = (x - dy, y + dx)
                c4x, c4y = (c3x - dx, c3y - dy)
                if (c3x, c3y) in tree_list and (c4x, c4y) in tree_list:
                    square_count += 1
    return square_count


total_squares = 0
for this_tree in tree_locations:
    total_squares += count_squares(this_tree, tree_locations, map_size)
    total_squares += count_rotated_squares(this_tree, tree_locations, map_size)

print(f"Part 2: {total_squares}")
