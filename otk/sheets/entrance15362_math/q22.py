"""ข้อ 22 — a ≥ 2; the best corner is then (4, 3), and 4(a² − 1) + 3a = 41 gives a = 3.

``check`` raises a until the best of the four corners reaches the value."""
from math import sqrt

PARAMS = {'top': 41}
ANSWER = 3
VARIANTS = [{'top': 18}, {'top': 72}]


def solve(top=41):
    return (-3 + sqrt(9 + 16 * (top + 4))) / 8


def check(top=41):
    lo, hi = 2.0, 100.0
    for _ in range(100):
        a = (lo + hi) / 2
        best = max((a * a - 1) * x + a * y for x, y in ((2, 1), (4, 1), (4, 3), (2, 5)))
        lo, hi = (a, hi) if best < top else (lo, a)
    return round(lo, 9)
