"""ข้อ 8 — bᵏ/((bᵏ + 1)(bᵏ⁺¹ + 1)) = (1/(b − 1))(1/(bᵏ + 1) − 1/(bᵏ⁺¹ + 1)) (b = 2): telescoping to 1/((b − 1)(b + 1)) = 1/3.

The answer is the sum. ``check`` adds 80 terms in exact arithmetic.
"""

from fractions import Fraction

PARAMS = {"b": 2}
ANSWER = 1 / 3
VARIANTS = [{"b": 3}, {"b": 5}, {"b": 10}]
TOL = 1e-12


def solve(b=2):
    return 1 / ((b - 1) * (b + 1))


def check(b=2):
    return float(sum(Fraction(b ** k, (b ** k + 1) * (b ** (k + 1) + 1)) for k in range(1, 81)))
