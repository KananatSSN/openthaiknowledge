"""ข้อ 17 — The powers of x, y and z cancel: ∛(16 · 5/10) = 2.

``check`` puts numbers in for x, y and z; c is the 256."""
from math import sqrt

PARAMS = {'c': 256}
ANSWER = 2
TOL = 1e-06
VARIANTS = [{'c': 2916}]


def solve(c=256):
    return round((sqrt(c) / 2) ** (1 / 3), 9)


def check(c=256):
    v = {round((sqrt(c * y ** 4 * z ** 6 / x ** 2) * sqrt(25 * y ** 4 / x ** 4 / z ** 4) / sqrt(100 * y ** 8 * z ** 2 / x ** 6)) ** (1 / 3), 6) for x in (1, 2, 3) for y in (1, 2) for z in (1, 2)}
    return v.pop() if len(v) == 1 else None

