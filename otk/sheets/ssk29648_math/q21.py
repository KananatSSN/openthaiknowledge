"""ข้อ 1.21 — a white cell in a view makes its whole line transparent; solid cubes can sit only where both views are shaded: 4 + 9 + 6 + 4
= 23 places, which cover every shaded cell. At least 64 − 23 = 41 cubes are transparent.

The answer is the fewest transparent cubes. Views give rows top to bottom (1 shaded). ``solve`` multiplies row counts; ``check`` places
every allowed solid cube and confirms the views."""

PARAMS = {'front': ((0, 0, 1, 1), (0, 1, 1, 1), (1, 1, 0, 1), (0, 1, 0, 1)), 'side': ((0, 1, 1, 0), (1, 0, 1, 1), (0, 1, 1, 0), (0, 0, 1, 1))}
ANSWER = 41
VARIANTS = [{'front': ((1, 1, 1, 1), (0, 1, 1, 1), (1, 1, 0, 1), (0, 1, 0, 1))}, {'side': ((0, 1, 1, 0), (1, 1, 1, 1), (0, 1, 1, 0), (0, 0, 1, 1))}, {'front': ((0, 0, 1, 1), (0, 1, 1, 1), (1, 1, 1, 1), (0, 1, 0, 1))}]
NOTE = "Every view row with a shaded cell also has a shaded cell in the other view's row, so the largest solid set shows the views exactly."


def solve(front=((0, 0, 1, 1), (0, 1, 1, 1), (1, 1, 0, 1), (0, 1, 0, 1)), side=((0, 1, 1, 0), (1, 0, 1, 1), (0, 1, 1, 0), (0, 0, 1, 1))):
    n = len(front)
    solid = sum(sum(front[z]) * sum(side[z]) for z in range(n))
    return n ** 3 - solid


def check(front=((0, 0, 1, 1), (0, 1, 1, 1), (1, 1, 0, 1), (0, 1, 0, 1)), side=((0, 1, 1, 0), (1, 0, 1, 1), (0, 1, 1, 0), (0, 0, 1, 1))):
    n = len(front)
    solid = {(x, y, z) for z in range(n) for x in range(n) for y in range(n) if front[z][x] and side[z][y]}
    seen_f = tuple(tuple(int(any((x, y, z) in solid for y in range(n))) for x in range(n)) for z in range(n))
    seen_s = tuple(tuple(int(any((x, y, z) in solid for x in range(n))) for y in range(n)) for z in range(n))
    assert seen_f == tuple(map(tuple, front)) and seen_s == tuple(map(tuple, side))
    return n ** 3 - len(solid)
