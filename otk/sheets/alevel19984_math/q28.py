"""ข้อ 28 — d = −3 and a₁ = −2, so the series is geometric: (1/9)/(1 − 1/27) = 3/26 and s + t = 29.

``check`` adds 60 terms and finds the nearest simple fraction."""
from fractions import Fraction

PARAMS = {'a6': -17, 'a17': -50}
ANSWER = 29
VARIANTS = [{'a6': -10, 'a17': -21}, {'a6': -12, 'a17': -34}, {'a6': -16, 'a17': -49}]


def solve(a6=-17, a17=-50):
    d = (a17 - a6) // 11
    total = Fraction(3) ** (a6 - 5 * d) / (1 - Fraction(3) ** d)
    return total.numerator + total.denominator


def check(a6=-17, a17=-50):
    d = Fraction(a17 - a6, 17 - 6)
    assert d.denominator == 1
    total = sum(Fraction(3) ** int(a6 + (n - 6) * d) for n in range(1, 61))
    s = total.limit_denominator(10 ** 6)
    return s.numerator + s.denominator
