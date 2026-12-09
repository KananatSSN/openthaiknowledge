"""ข้อ 5 — 1/(2·3) + … + 1/(49·50) telescopes to 1/2 − 1/50 = 12/25 (option 3).

The answer is the sum. ``check`` adds the fractions exactly.
"""

from fractions import Fraction

PARAMS = {"a": 2, "b": 49}
ANSWER = 12 / 25
VARIANTS = [{"b": 9}, {"a": 1}, {"a": 5, "b": 99}]
TOL = 1e-12


def solve(a=2, b=49):
    return float(Fraction(1, a) - Fraction(1, b + 1))


def check(a=2, b=49):
    return float(sum(Fraction(1, k * (k + 1)) for k in range(a, b + 1)))
