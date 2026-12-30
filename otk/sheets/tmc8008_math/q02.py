"""ข้อ 2 — b + c = 20 and bc = 23, so (b − c)² = 400 − 92 = 308.

``check`` computes the two numbers; q is the 23."""
from math import sqrt

PARAMS = {'q': 23}
ANSWER = 308
TOL = 1e-9
VARIANTS = [{'q': 19}]


def solve(q=23):
    return 400 - 4 * q


def check(q=23):
    lo, hi = 10.0, 20.0                                         # the larger one is between 10 and 20
    for _ in range(200):
        b = (lo + hi) / 2
        lo, hi = (b, hi) if b * (20 - b) > q else (lo, b)
    assert abs(b - 10 - sqrt(100 - q)) < 1e-9
    return (2 * b - 20) ** 2

