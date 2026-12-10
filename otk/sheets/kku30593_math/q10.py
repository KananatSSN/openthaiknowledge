"""ข้อ 10 — y = −x² + 4x − 5 on [0, 5]: the vertex gives −1, the end x = 5 gives −10, so −10 ≤ y ≤ −1.

The answer is (least, greatest). ``check`` scans the interval."""

from fractions import Fraction

PARAMS = {'b': 4, 'c': -5, 'lo': 0, 'hi': 5}
ANSWER = (-10, -1)
VARIANTS = [{'hi': 1}, {'lo': 3}, {'b': 2, 'c': 0, 'lo': -2, 'hi': 4}]


def solve(b=4, c=-5, lo=0, hi=5):
    f = lambda x: -x * x + b * x + c
    h = Fraction(b, 2)
    cands = [f(lo), f(hi)] + ([f(h)] if lo <= h <= hi else [])
    m, M = min(cands), max(cands)
    return (int(m) if m == int(m) else float(m), int(M) if M == int(M) else float(M))


def check(b=4, c=-5, lo=0, hi=5):
    vals = [-(x * x) + b * x + c for x in (lo + (hi - lo) * Fraction(k, 600) for k in range(601))]
    m, M = min(vals), max(vals)
    return (int(m) if m.denominator == 1 else float(m), int(M) if M.denominator == 1 else float(M))
