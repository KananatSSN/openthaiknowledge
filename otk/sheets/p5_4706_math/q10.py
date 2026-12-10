"""ข้อ 10 — 1 3/4 ÷ 21/48 = 4 days (option 4).

The depth and the daily rate are (whole, numerator, denominator). The answer is the number of days. ``check`` digs day by day."""

from fractions import Fraction

PARAMS = {'depth': (1, 3, 4), 'rate': (0, 21, 48)}
ANSWER = 4
VARIANTS = [{'rate': (0, 7, 24)}, {'depth': (2, 5, 8)}, {'depth': (3, 0, 1), 'rate': (0, 3, 4)}]


def solve(depth=(1, 3, 4), rate=(0, 21, 48)):
    d = depth[0] + Fraction(depth[1], depth[2])
    r = rate[0] + Fraction(rate[1], rate[2])
    v = d / r
    return int(v) if v.denominator == 1 else float(v)


def check(depth=(1, 3, 4), rate=(0, 21, 48)):
    d = depth[0] + Fraction(depth[1], depth[2])
    r = rate[0] + Fraction(rate[1], rate[2])
    dug, n = Fraction(0), 0
    while dug < d:
        dug += r
        n += 1
    return n if dug == d else float(d / r)
