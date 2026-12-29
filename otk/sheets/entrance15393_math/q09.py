"""ข้อ 9 — |2x² − 4| ≥ 6x² gives 4 − 2x² ≥ 6x², x² ≤ 1/2: the greatest x is about 0.71.

``check`` scans for the greatest solution."""
from math import sqrt

PARAMS = {'c': 4}
ANSWER = '2'
VARIANTS = [{'c': 12}]


def _pick(x):
    return ', '.join(str(i) for i, (a, b) in enumerate(((-1, 0.5), (0.5, 1), (1, 1.5), (1.5, 2)), 1) if a <= x < b)


def solve(c=4):
    return _pick(sqrt(c / 8))


def check(c=4):
    return _pick(max(x for x in (k / 1000 for k in range(-9000, 9001)) if abs(2 * x * x - c) / 3 >= 2 * x * x))
