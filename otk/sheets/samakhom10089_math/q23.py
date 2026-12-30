"""ข้อ 23 — Each bracket is 2 − 1/2ᵏ, so S = 200 − (1 − 1/2¹⁰⁰) = 199 + 1/2¹⁰⁰ and A = 199.

``check`` adds exact fractions; n is the last exponent."""
from fractions import Fraction

PARAMS = {'n': 100}
ANSWER = 199
VARIANTS = [{'n': 40}]


def solve(n=100):
    return 2 * n - 1


def check(n=100):
    total, bracket = Fraction(0), Fraction(1)
    for k in range(1, n + 1):
        bracket += Fraction(1, 2 ** k)
        total += bracket
    return total.numerator // total.denominator
