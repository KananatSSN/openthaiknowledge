"""ข้อ 37 — The left side is 0 (odd function); a − a² + 2 = 0 with a > 0 gives a = 2.

``check`` integrates in strips and bisects."""
from math import sqrt

PARAMS = {'low': -1}
ANSWER = 2
VARIANTS = [{'low': -2}]


def solve(low=-1):
    c = low * low - low
    return (1 + sqrt(1 + 4 * c)) / 2


def check(low=-1):
    def area(a, n=200):
        h = (a - low) / n
        return sum((1 - 2 * (low + (i + 0.5) * h)) * h for i in range(n))
    lo, hi = 0.5, 20.0
    for _ in range(80):
        a = (lo + hi) / 2
        lo, hi = (a, hi) if area(a) > 0 else (lo, a)
    return lo
