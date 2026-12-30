"""ข้อ 129 — log a = (6/5) log b turns the first equation into 12b/5 = 3a, a = 4b/5, so b^(1/5) = 4/5: b = (4/5)⁵, a = (4/5)⁶.

``check`` bisects for b < 1 along a¹⁰ = b¹²; k is the 3 in b^(3a)."""
from math import log

PARAMS = {'k': 3}
ANSWER = ((4 / 5) ** 6, (4 / 5) ** 5)
VARIANTS = [{'k': 4}]


def solve(k=3):
    t = 12 / (5 * k)
    return t ** 6, t ** 5


def check(k=3):
    def gap(b):
        a = b ** 1.2
        return (2 * b * log(a) - k * a * log(b)) / log(b)
    lo, hi = 1e-9, 1 - 1e-9
    assert gap(lo) > 0 > gap(hi)
    for _ in range(200):
        b = (lo + hi) / 2
        lo, hi = (b, hi) if gap(b) > 0 else (lo, b)
    return lo ** 1.2, lo
