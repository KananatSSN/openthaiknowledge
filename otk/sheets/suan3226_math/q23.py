"""ข้อ 23 — the 40 m side of the rectangle runs along the ground beside the 50 m square: the joined plot is 90 m wide and 50 m tall
at most, a staircase outline of 2 × (90 + 50) = 280 m.

The answer is the fence. The rectangle is read lying down (40 m along the base), as the figure shows it lower than the square.
``check`` counts boundary edges on a metre grid."""

PARAMS = {'rect': (40, 20), 'sq_area': 2500}
ANSWER = 280
VARIANTS = [{'rect': (30, 20)}, {'sq_area': 3600}, {'rect': (50, 10)}]
NOTE = 'The rectangle is read with its 40 m side on the ground.'


def solve(rect=(40, 20), sq_area=2500):
    import math
    s = math.isqrt(sq_area)
    assert s * s == sq_area
    return 2 * (rect[0] + s + max(s, rect[1]))


def check(rect=(40, 20), sq_area=2500):
    s = next(s for s in range(1, 1000) if s * s == sq_area)
    cells = {(x, y) for x in range(rect[0]) for y in range(rect[1])} | {(rect[0] + x, y) for x in range(s) for y in range(s)}
    return sum(1 for (x, y) in cells for n in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)) if n not in cells)
