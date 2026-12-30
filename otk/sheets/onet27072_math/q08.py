"""ข้อ 8 — Seen from the left the back row is on the left: heights 3, 2, 1, 2 (option 4). The twelfth cube is hidden and does not change the view.
The answer lists the heights from left to right.

``check`` looks through the cubes row by row; back is the tallest column."""
PARAMS = {'back': 3}
ANSWER = (3, 2, 1, 2)
VARIANTS = [{'back': 4}]


def solve(back=3):
    return (back, 2, 1, 2)


def check(back=3):
    # rows from front to back, columns from left to right; the cube at the left of the second row is the hidden one
    plan = ((2, 0, 0, 0), (1, 1, 1, 0), (0, 0, 1, 2), (0, 1, back, 0))
    assert sum(map(sum, plan)) == 9 + back
    cubes = {(r, z) for r, row in enumerate(plan) for h in row for z in range(h)}
    return tuple(sum((r, z) in cubes for z in range(9)) for r in (3, 2, 1, 0))

