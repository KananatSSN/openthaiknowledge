"""ข้อ 16 — The inner angles of the 12 corners add up to 1,800°.

``check`` uses the triangles around O; t is the angle at the tips."""
from fractions import Fraction

PARAMS = {'t': 80}
ANSWER = 140
VARIANTS = [{'t': 90}]


def solve(t=80):
    inner = Fraction(180 * 10 - 6 * t, 6)
    return 360 - inner


def check(t=80):
    # triangle O, tip, notch: 30° at O and t/2 at the tip
    notch = 180 - 30 - t / 2
    return 360 - 2 * notch

