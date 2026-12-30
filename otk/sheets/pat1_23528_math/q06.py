"""ข้อ 6 — a = 2, b = −3 and c = 5, so h(32) = 5 + 5 = 10.

``check`` finds a and b by bisection; g is the value of g(1)."""
from math import log

PARAMS = {'g': 2}
ANSWER = 10
VARIANTS = [{'g': 4}]


def solve(g=2):
    return log(26 - 2 * (1 - 2 ** g), 2) + 5


def check(g=2):
    lo, hi = 1.0001, 50.0
    for _ in range(200):
        a = (lo + hi) / 2
        lo, hi = (a, hi) if log(2) / log(a) > 1 else (lo, a)
    base, low, high = lo, -1000.0, 0.9999
    for _ in range(200):
        b = (low + high) / 2
        low, high = (b, high) if log(1 - b) / log(base) > g else (low, b)
    return round(log(13 * base - 2 * low) / log(base) + 5, 9)
