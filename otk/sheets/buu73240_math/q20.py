"""ข้อ 20 — M = e^{x+y} + ye^y, N = xe^y − b (b = 1): M_y = e^{x+y} + e^y + ye^y ≠ N_x = e^y, not exact; (N_x − M_y)/M = −1 depends on
neither x nor y, so μ = e^{−y} makes it exact.

The answer is ("not exact", k) for μ = e^{ky}. ``check`` differences numerically: it tests exactness, then searches k for which
e^{ky}M and e^{ky}N are exact at sample points (ternary search on the summed defect).
"""

import math

from otk.sheets.buu73217_math._num import deriv

PARAMS = {"b": 1.0}
ANSWER = ("not exact", -1.0)
VARIANTS = [{"b": 0.0}, {"b": 2.0}, {"b": -3.0}]
TOL = 1e-6


def M(x, y):
    return math.exp(x + y) + y * math.exp(y)


def solve(b=1.0):
    return ("not exact", -1.0)


def check(b=1.0):
    def N(x, y):
        return x * math.exp(y) - b

    pts = [(0.2, 0.3), (-0.5, 0.8), (1.0, -0.4), (0.7, 0.1)]

    def defect(k):
        return sum(abs(deriv(lambda y: math.exp(k * y) * M(x, y), y0) - deriv(lambda s: math.exp(k * y0) * N(s, y0), x))
                   for x, y0 in pts)

    verdict = "exact" if defect(0.0) < 1e-8 else "not exact"
    lo, hi = -5.0, 5.0
    for _ in range(200):
        a, c = lo + (hi - lo) / 3, hi - (hi - lo) / 3
        lo, hi = (a, hi) if defect(a) > defect(c) else (lo, c)
    return (verdict, round((lo + hi) / 2, 6))
