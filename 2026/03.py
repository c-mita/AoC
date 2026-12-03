"""
Hunt for squares in a set of points...

Part 1:
    Look for the "top" of our square:
    For each row, consider all pairs of points in that row. These make up the
    top of our square and constrain what the other two points must be. Check if
    those are also in the set of points.

Part 2:
    We still look for our "top" side of the square, but now it may be rotated
    by up to 90 degrees.
    Again a pair-wise search, but filter out sides that are past that 90
    degree turn to avoid double counting squares.

    The n^2 search hurts a little more compared to part 1 but oh well...
"""


def parse_grid(lines):
    grid = {}
    for r, line in enumerate(lines):
        for c, symbol in enumerate(line.strip()):
            if symbol == "#":
                grid[(r, c)] = "#"
    return grid


def find_squares(grid):
    corners = [k for k in grid]

    def corner_pairs(corners):
        for left in range(len(corners)):
            r, c = corners[left]
            for right in range(left + 1, len(corners)):
                nr, nc = corners[right]
                if nr < r:
                    raise ValueError("Not ordered")
                if nr > r:
                    break
                yield (r, c), (nr, nc)

    for top_left, top_right in corner_pairs(corners):
        side_length = top_right[1] - top_left[1]
        bottom_left = (top_left[0] + side_length, top_left[1])
        bottom_right = (top_right[0] + side_length, top_right[1])
        if bottom_left in grid and bottom_right in grid:
            yield (top_left, side_length)


def find_non_aligned_squares(grid):
    corners = [k for k in grid]

    def pairs():
        for l_idx in range(len(corners)):
            for r_idx in range(l_idx + 1, len(corners)):
                left = corners[l_idx]
                right = corners[r_idx]
                # we want to match one side of a square "per square"
                # we know l_row <= r_row
                # if r_col <= l_col then this is not the "top" side rotated
                # it actually corresponds to a differnt side so we can skip it
                # and know that this square will be accounted for by a
                # different pair
                if right[1] <= left[1]:
                    continue
                yield left, right

    # we pretend this line is the "top" of the square, but maybe rotated by
    # 90 degrees clockwise about the top_left corner (so the top_right is
    # now at the bottom)
    for top_left, top_right in pairs():
        rdiff = top_right[0] - top_left[0]
        cdiff = top_right[1] - top_left[1]

        bottom_left = top_left[0] + cdiff, top_left[1] - rdiff
        bottom_right = top_right[0] + cdiff, top_right[1] - rdiff

        if bottom_left in grid and bottom_right in grid:
            yield (top_left, top_right, bottom_left, bottom_right)


data = {}
with open("03.txt") as input_f:
    data = parse_grid(input_f)

squares = sum(1 for _ in find_squares(data))
print(squares)

unaligned_squares = sum(1 for _ in find_non_aligned_squares(data))
print(unaligned_squares)
