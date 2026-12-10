"""ข้อ 2 — 2x = 25% of y gives y = 8x, so y/40 = x/5 = 20% of x.

The answer is the percentage. ``check`` uses x = 100."""

from fractions import Fraction

PARAMS = {'k': 2, 'pct': 25, 'd': 40}
ANSWER = 20
VARIANTS = [{'d': 20}, {'k': 4}, {'pct': 50}]


def solve(k=2, pct=25, d=40):
    v = Fraction(100 * k * 100, pct * d)
    return int(v) if v.denominator == 1 else float(v)


def check(k=2, pct=25, d=40):
    x = 100.0
    y = k * x * 100 / pct
    v = 100 * (y / d) / x
    return int(round(v)) if abs(v - round(v)) < 1e-9 else v
