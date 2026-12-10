"""ข้อ 14 — L = 3w + 4 and 2(L + w) > 128 give w > 15, so the area Lw = (3w + 4)w exceeds 49·15 = 735 (option 3).

The answer is the area's lower bound for L = pw + q and perimeter above P. ``check`` scans w just above the bound."""

from fractions import Fraction

PARAMS = {'p': 3, 'q': 4, 'P': 128}
ANSWER = 735
VARIANTS = [{'P': 100}, {'q': 2}, {'p': 2, 'q': 6, 'P': 120}]
TOL = 1e-2


def solve(p=3, q=4, P=128):
    w = Fraction(P - 2 * q, 2 * (p + 1))
    v = (p * w + q) * w
    return int(v) if v.denominator == 1 else float(v)


def check(p=3, q=4, P=128):
    best = None
    for i in range(1, 100001):
        w = i / 1000
        if 2 * ((p * w + q) + w) > P:
            a = (p * w + q) * w
            best = a if best is None else min(best, a)
    # the infimum is approached from above; the grid step bounds the gap
    v = best
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v
