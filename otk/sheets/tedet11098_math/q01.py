"""ข้อ 1 — 2√(ab) + 3√(ab).

``check`` takes several values of a; p is the product 4."""
from math import isqrt, sqrt

PARAMS = {'p': 4}
ANSWER = 10
VARIANTS = [{'p': 9}]


def solve(p=4):
    return 5 * isqrt(p)


def check(p=4):
    out = {round(a * sqrt(4 * (p / a) / a) + p / a * sqrt(9 * a / (p / a)), 9) for a in (0.5, 1, 3, 7)}
    return out.pop() if len(out) == 1 else None

