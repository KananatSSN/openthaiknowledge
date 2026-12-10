"""ข้อ 21 — f = x⁴/4 + x³: f′ = x²(x + 3), so the only critical point in [−1, 2] is 0; f(−1) = −3/4, f(0) = 0, f(2) = 12: the maximum is 12
at x = 2, the minimum −3/4 at x = −1.

The answer is ((x, maximum), (x, minimum)) on [lo, hi]. ``check`` scans the interval densely."""

from fractions import Fraction

PARAMS = {'lo': -1, 'hi': 2}
ANSWER = ((2, 12), (-1, -0.75))
VARIANTS = [{'lo': -4}, {'hi': 1}, {'lo': -2, 'hi': 3}]
TOL = 1e-6


def solve(lo=-1, hi=2):
    f = lambda x: Fraction(x) ** 4 / 4 + Fraction(x) ** 3
    cand = [x for x in (lo, hi, 0, -3) if lo <= x <= hi]
    hi_x = max(cand, key=f)
    lo_x = min(cand, key=f)
    fix = lambda v: int(v) if v.denominator == 1 else float(v)
    return ((hi_x, fix(f(hi_x))), (lo_x, fix(f(lo_x))))


def check(lo=-1, hi=2):
    f = lambda x: x ** 4 / 4 + x ** 3
    N = 300000
    xs = [lo + (hi - lo) * i / N for i in range(N + 1)]
    mx, mn = max(xs, key=f), min(xs, key=f)
    r = lambda v: int(round(v)) if abs(v - round(v)) < 1e-6 else round(v, 6)
    return ((r(mx), r(f(mx))), (r(mn), r(f(mn))))
