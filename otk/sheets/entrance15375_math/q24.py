"""ข้อ 24 — (−2 − a)/5 = −3/5 gives a = 1; the middle of (1, −1) and (5, −7) is (3, −4), 5 from the origin.

``check`` tries values of a and measures the three points' distances (the median of a triangle)."""
from math import hypot, sqrt

PARAMS = {'slope': (-3, 5), 'q': (5, -7)}
ANSWER = 5
VARIANTS = [{'slope': (1, 5)}, {'q': (9, -23)}]


def solve(slope=(-3, 5), q=(5, -7)):
    a = -2 - 5 * slope[0] / slope[1]
    return hypot((a + q[0]) / 2, (-a + q[1]) / 2)


def check(slope=(-3, 5), q=(5, -7)):
    (a,) = [a for a in range(-50, 51) if (-2 - a) * slope[1] == slope[0] * (1 - -4)]
    one, two = 2 * a * a, q[0] ** 2 + q[1] ** 2
    side = (a - q[0]) ** 2 + (-a - q[1]) ** 2
    return sqrt(2 * one + 2 * two - side) / 2
