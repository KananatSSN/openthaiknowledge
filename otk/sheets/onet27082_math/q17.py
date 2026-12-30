"""ข้อ 17 — The powers of x, y and z cancel (11 − 2 − 9 = 0 and so on), and 12 · 3/6 = 6.

``check`` puts numbers in for x, y and z; c is the 144."""
from math import sqrt

PARAMS = {'c': 144}
ANSWER = 6
TOL = 1e-06
VARIANTS = [{'c': 576}]


def solve(c=144):
    return sqrt(c * 9 / 36)


def check(c=144):
    v = {round(sqrt(c * x ** 11 * y ** 10 * z ** 9) * sqrt(9 / (x * x * y * y * z ** 5)) / sqrt(36 * x ** 9 * y ** 8 * z ** 4), 6) for x in (1, 2, 3) for y in (1, 2) for z in (1, 2)}
    return v.pop() if len(v) == 1 else None

