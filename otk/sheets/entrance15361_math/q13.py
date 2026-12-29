"""ข้อ 13 — ก both sides say (p and q) → r, a tautology; ข the larger root (−1 + √(1 − 4a))/2 lies in (−1/2, 0) when 0 < a < 1/4.

``check`` uses a truth table, and the values −x² − x taken on (−1/2, 0)."""
from itertools import product
from math import sqrt

PARAMS = {'lo': 0, 'hi': 0.25}
ANSWER = 'ก, ข'
VARIANTS = [{'lo': 0.25, 'hi': 1}, {'lo': 0.2, 'hi': 0.24}]


def _label(*truth):
    return ', '.join(n for n, t in zip('กข', truth) if t) or 'ไม่มี'


def solve(lo=0, hi=0.25):
    mid = (max(lo, 0) + min(hi, 0.25)) / 2
    return _label(True, lo < mid < hi and -0.5 < (-1 + sqrt(1 - 4 * mid)) / 2 < 0)


def check(lo=0, hi=0.25):
    def imp(a, b):
        return not a or b
    first = all(imp(p, imp(q, r)) == imp(q, imp(p, r)) for p, q, r in product((True, False), repeat=3))
    return _label(first, any(lo < -x * x - x < hi for x in (-i / 2000 for i in range(1, 1000))))
