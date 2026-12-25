"""ข้อ 16 — the focus is (−2, 0), at |−4 − 6|/√5 = 2√5 from the line.

8 is ``k``. ``check`` looks for the nearest point of the line."""
import math

PARAMS = {'k': 8}
ANSWER = 2 * math.sqrt(5)
TOL = 1e-6
VARIANTS = [{'k': 4}, {'k': -12}, {'k': 20}]


def solve(k):
    return abs(2 * -k / 4 - 6) / math.sqrt(5)


def check(k):
    d = lambda x: math.hypot(x + k / 4, 6 - 2 * x)
    lo, hi = -100.0, 100.0
    for _ in range(200):
        a, b = lo + (hi - lo) / 3, hi - (hi - lo) / 3
        lo, hi = (a, hi) if d(a) > d(b) else (lo, b)
    return d(lo)
