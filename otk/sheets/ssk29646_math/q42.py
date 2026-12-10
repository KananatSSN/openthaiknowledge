"""ข้อ 2.7 — sheep = 2(goats − 15) and goats − 15 = 5(sheep − 45) give 9g = 360: 40 goats.

The answer is the goats. ``check`` tries every herd."""

from fractions import Fraction

PARAMS = {'g_out': 15, 'k1': 2, 's_out': 45, 'k2': 5}
ANSWER = 40
VARIANTS = [{'s_out': 36}, {'k1': 3, 's_out': 28}, {'g_out': 10, 's_out': 27}]


def solve(g_out=15, k1=2, s_out=45, k2=5):
    # s = k1(g − g_out); g − g_out = k2(s − s_out)
    g = g_out + Fraction(k2 * s_out, k1 * k2 - 1)
    return int(g) if g.denominator == 1 else float(g)


def check(g_out=15, k1=2, s_out=45, k2=5):
    for g in range(1, 10 ** 4):
        s = k1 * (g - g_out)
        if g - g_out == k2 * (s - s_out):
            return g
    return None
