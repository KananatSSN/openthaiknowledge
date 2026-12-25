"""ข้อ 13 — x² + 1 − 2x³ = (1 − x)(2x² + x + 1), so the expression is √(1 − x)·(2x² + x + 1)/(x² + 1) → 0·2 = 0.

The root is the power (1 − x)^s, s = ½ as printed. ``check`` evaluates just below 1."""
from fractions import Fraction

PARAMS = {'s': Fraction(1, 2)}
ANSWER = 0
TOL = 1e-4
VARIANTS = [{'s': 1}, {'s': Fraction(1, 3)}, {'s': 0}]


def solve(s):
    return 2 if s == 1 else 0                            # 2·(1 − x)^(1 − s)


def check(s):
    x = 1 - 1e-10
    return (1 - 2 * x ** 3 / (x * x + 1)) / (1 - x) ** float(s)
