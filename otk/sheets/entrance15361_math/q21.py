"""ข้อ 21 — the corners are (0, 6), (0, 8) and (2, 4); the largest P is 2a² + 4a when a > 2, and 8a otherwise.

``check`` raises a until the best corner reaches the value."""
from math import sqrt

PARAMS = {'top': 70}
ANSWER = 5
VARIANTS = [{'top': 48}, {'top': 30}]


def solve(top=70):
    a = -1 + sqrt(1 + top / 2)
    return a if a > 2 else top / 8


def check(top=70):
    lo, hi = 0.0, 100.0
    for _ in range(100):
        a = (lo + hi) / 2
        best = max(a * a * x + a * y for x, y in ((0, 6), (0, 8), (2, 4)))
        lo, hi = (a, hi) if best < top else (lo, a)
    return lo
