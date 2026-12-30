"""ข้อ 4 — 105/40, 86/40, 104/40 and 91/40: green tea has more than butterfly pea. The answer is the option number.

``check`` compares exact fractions; g is the 11 of green tea."""
from fractions import Fraction

PARAMS = {'g': 11}
ANSWER = 4
VARIANTS = [{'g': 3}]


def solve(g=11):
    return 4 if 80 + g > 86 else None


def check(g=11):
    p, a, m, t = Fraction(21, 8), Fraction(43, 20), Fraction(13, 5), 2 + Fraction(g, 40)
    ok = (p == min(p, a, m, t), m == max(p, a, m, t), p < a, t > a)
    return next((k for k, w in enumerate(ok, 1) if w), None)

