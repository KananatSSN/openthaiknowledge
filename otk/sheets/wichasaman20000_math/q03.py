"""ข้อ 3 — 2ˣ3ˣ = 6ˣ, so 6ˣ = 6^(4x − 6) and x = 2, which lies in [2, 4).

The answer is the option interval [lo, hi) holding x for 6ˣ = (6^(ax − b))². ``check`` bisects on the
original equation in logarithms."""

import math
from fractions import Fraction

OPTIONS = ((-4, -2), (-2, 0), (0, 2), (2, 4), (4, 6))
PARAMS = {'a': 2, 'b': 3}
ANSWER = (2, 4)
VARIANTS = [{'b': 1}, {'a': 1, 'b': 2}, {'a': 3, 'b': 12}]


def _pick(x):
    hits = [o for o in OPTIONS if o[0] <= x < o[1]]
    return hits[0] if len(hits) == 1 else None


def solve(a=2, b=3):
    return _pick(Fraction(2 * b, 2 * a - 1))          # x = 2(ax − b)


def check(a=2, b=3):
    g = lambda x: x * math.log(2) + x * math.log(3) - 2 * (a * x - b) * math.log(6)
    lo, hi = -100.0, 100.0
    if g(lo) < 0:
        lo, hi = hi, lo
    for _ in range(200):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if g(mid) > 0 else (lo, mid)
    return _pick(round(lo, 9))
