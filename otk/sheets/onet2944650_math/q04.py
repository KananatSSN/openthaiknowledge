"""ข้อ 4 — 1/2 + 2/3 − 1 = 1/6.

``solve`` adds exponents; ``check`` compares values at several y."""
from fractions import Fraction

PARAMS = {'d': 1}                               # over yᵈ
ANSWER = 1
VARIANTS = [{'d': 0}]                           # y^(7/6)
POWERS = (Fraction(1, 6), Fraction(7, 6), Fraction(3), Fraction(-2, 3), Fraction(-1, 3))


def solve(d=1):
    return POWERS.index(Fraction(1, 2) + Fraction(2, 3) - d) + 1


def check(d=1):
    return next(i for i, p in enumerate(POWERS, 1)
                if all(abs(y ** 0.5 * (y * y) ** (1 / 3) / y ** d - y ** float(p)) < 1e-9 for y in (0.3, 2, 7)))
