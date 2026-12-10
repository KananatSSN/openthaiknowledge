"""ข้อ 20 — 1/((2k − 1)(2k + 3)) = ¼(1/(2k − 1) − 1/(2k + 3)) for k = 1, …, 9: ¼(1 + 1/3 − 1/19 − 1/21) = 41/133, A + B = 174.

The answer is A + B. ``check`` adds the terms exactly."""

from fractions import Fraction

PARAMS = {'last': 357}
ANSWER = 174
VARIANTS = [{'last': 77}, {'last': 21}, {'last': 1677}]


def solve(last=357):
    K = next(k for k in range(1, 1000) if (2 * k - 1) * (2 * k + 3) == last)
    s = Fraction(1, 4) * (1 + Fraction(1, 3) - Fraction(1, 2 * K + 1) - Fraction(1, 2 * K + 3))
    return s.numerator + s.denominator


def check(last=357):
    s, k = Fraction(0), 1
    while (2 * k - 1) * (2 * k + 3) <= last:
        s += Fraction(1, (2 * k - 1) * (2 * k + 3))
        k += 1
    return s.numerator + s.denominator
