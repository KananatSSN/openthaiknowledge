"""ข้อ 10 — 1 < −2x ≤ 2 gives −1 ≤ x < −1/2 (option 2).

The answer is (lo, lo closed, hi, hi closed) for p < kx ≤ q (k = −2). ``check`` tests a grid."""

from fractions import Fraction

PARAMS = {'p': 1, 'q': 2, 'k': -2}
ANSWER = (-1, True, -0.5, False)
VARIANTS = [{'q': 6}, {'p': -4}, {'k': 3, 'p': -3, 'q': 9}]


def solve(p=1, q=2, k=-2):
    lo1, hi1 = Fraction(p, k), Fraction(q, k)
    # dividing by k < 0 swaps the ends: p < kx becomes x < p/k (open), kx <= q becomes x >= q/k (closed)
    if k < 0:
        lo, lc, hi, hc = hi1, True, lo1, False
    else:
        lo, lc, hi, hc = lo1, False, hi1, True
    num = lambda v: int(v) if v.denominator == 1 else float(v)
    return (num(lo), lc, num(hi), hc)


def check(p=1, q=2, k=-2):
    xs = [Fraction(i, 24) for i in range(-2400, 2401)]
    sol = [x for x in xs if p < k * x <= q]
    lo, hi = min(sol), max(sol)
    step = Fraction(1, 24)
    # the bounds are multiples of 1/24 here, so an open end is the first grid point outside the solutions
    lo_end = lo if k * lo in (p, q) else lo - step
    hi_end = hi if k * hi in (p, q) else hi + step
    lc, hc = lo_end == lo, hi_end == hi
    num = lambda v: int(v) if v.denominator == 1 else float(v)
    return (num(lo_end), lc, num(hi_end), hc)
