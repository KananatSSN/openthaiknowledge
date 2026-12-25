"""ข้อ 19 — Σy = 8Σx + 8(13.5) gives Σx = 48; Σxy = 8Σx² + 13.5Σx gives Σx² = 348; variance = 348/8 − 6² = 7.5.

The table holds symbols only. ``check`` builds data on the line, half at x̄ − s and half at x̄ + s, and finds the s
whose Σxy is the given one."""
from fractions import Fraction

PARAMS = {'m': 8, 'c': Fraction(27, 2), 'n': 8, 'sy': 492, 'sxy': 3432}
ANSWER = Fraction(15, 2)
VARIANTS = [{'sxy': 3500}, {'sy': 428}, {'m': 5, 'c': 2, 'n': 10, 'sy': 220, 'sxy': 1200}]


def solve(m, c, n, sy, sxy):
    sx = Fraction(sy - n * c) / m
    sxx = Fraction(sxy - c * sx) / m
    return sxx / n - (sx / n) ** 2


def check(m, c, n, sy, sxy):
    mean = float(Fraction(sy, n) - c) / m

    def total(s):
        xs = [mean - s, mean + s] * (n // 2)
        ys = [m * x + float(c) for x in xs]
        assert abs(sum(ys) - sy) < 1e-6
        return sum(x * y for x, y in zip(xs, ys))
    lo, hi = 0.0, 100.0
    for _ in range(100):
        s = (lo + hi) / 2
        lo, hi = (s, hi) if total(s) < sxy else (lo, s)
    return lo * lo
