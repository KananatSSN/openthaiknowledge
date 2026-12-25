"""ข้อ 31 — the ratios are 1/3 and −2/5, so aₙ/bₙ is geometric with first term 1/7 and ratio −5/6: the sum is 6/77.

``check`` adds 600 terms of the quotient series."""
from fractions import Fraction

PARAMS = {'sum_a': Fraction(3, 2), 'a1': 1, 'sum_b': 5, 'b1': 7}
ANSWER = Fraction(6, 77)
VARIANTS = [{'sum_b': 14}, {'sum_a': Fraction(4, 5)}, {'sum_a': Fraction(5, 4), 'sum_b': 4, 'b1': 6}]


def solve(sum_a, a1, sum_b, b1):
    r, s = 1 - Fraction(a1) / sum_a, 1 - Fraction(b1) / sum_b
    return Fraction(a1, b1) / (1 - r / s) if abs(r / s) < 1 else None


def check(sum_a, a1, sum_b, b1):
    r, s = float(1 - Fraction(a1) / sum_a), float(1 - Fraction(b1) / sum_b)
    assert abs(sum(a1 * r ** k for k in range(200)) - sum_a) < 1e-9
    assert abs(sum(b1 * s ** k for k in range(200)) - sum_b) < 1e-9
    return sum(a1 * r ** k / (b1 * s ** k) for k in range(600))
