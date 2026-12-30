"""ข้อ 27 — Each step: 30 along, 9 around the edge and 6 down.

``check`` follows the centre; n is the 4 steps."""
from fractions import Fraction

PARAMS = {'n': 4}
ANSWER = 180
VARIANTS = [{'n': 3}]


def solve(n=4):
    r = 6
    return n * ((36 - r) + Fraction(2 * 3 * r, 4) + (12 - r))


def check(n=4):
    x, y, way = Fraction(6), Fraction(12 * n + 6), Fraction(0)
    for k in range(1, n + 1):
        edge = 36 * k
        way += edge - x                          # roll to the edge
        x, y = Fraction(edge + 6), y - 6         # turn around the edge by 90°
        way += Fraction(90, 360) * 2 * 3 * 6
        floor = 12 * (n - k)
        way += y - (floor + 6)                   # fall along the wall
        y = Fraction(floor + 6)
    return way if y == 6 else None

