"""ข้อ 4 — The product of the three reciprocals. The answer is the option number.

``check`` takes one over the product; o lists the options."""
from fractions import Fraction

PARAMS = {'o': ('-8/15', '-3/10', '25/3', '15/8', '10/3')}
ANSWER = 5
VARIANTS = [{'o': ('10/3', '-3/10', '25/3', '15/8', '-8/15')}]


def solve(o=('-8/15', '-3/10', '25/3', '15/8', '10/3')):
    p = 1 / Fraction(-5, 2) * (1 / Fraction(-2, 5) ** 3) * (1 / Fraction(15, 8))
    return [Fraction(v) for v in o].index(p) + 1


def check(o=('-8/15', '-3/10', '25/3', '15/8', '10/3')):
    seen = Fraction(-5, 2) * Fraction(-8, 125) * Fraction(15, 8)
    ok = [k for k, v in enumerate(o, 1) if seen * Fraction(v) == 1]
    return ok[0] if len(ok) == 1 else None

