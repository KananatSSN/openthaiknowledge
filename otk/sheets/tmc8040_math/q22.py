"""ข้อ 22 — 12x² + 18x + 5 − q = 0 must have a double root: 324 = 48(5 − q), q = −7/4.

``check`` looks for the q at which the smallest gap is 0; m is the 18."""
PARAMS = {'m': 18}
ANSWER = -7 / 4
VARIANTS = [{'m': 12}]


def solve(m=18):
    return 5 - m * m / 48


def check(m=18):
    # gap between the curve and the line: 12x² + 7 − (2 + q − mx); the least value of 12x² + mx + 5 is q
    def g(x):
        return 12 * x * x + m * x + 5
    lo, hi = -10.0, 10.0
    for _ in range(300):
        a, b = lo + (hi - lo) / 3, hi - (hi - lo) / 3
        lo, hi = (lo, b) if g(a) < g(b) else (a, hi)
    return round(g(lo), 9)
