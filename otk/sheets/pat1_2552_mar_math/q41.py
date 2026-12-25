"""ข้อ 41 — a + b = 30 and 3.5a + 5.5b = 125 give a = 20, b = 10. The distances from 4.5 add to 55, and 55/80 = 11/16.

4.5 is ``mean``. ``check`` tries a."""
from fractions import Fraction

PARAMS = {'mean': Fraction(9, 2)}
ANSWER = Fraction(11, 16)
VARIANTS = [{'mean': Fraction(22, 5)}, {'mean': Fraction(91, 20)}, {'mean': Fraction(47, 10)}]
AGES = [Fraction(k, 2) for k in range(7, 13)]


def solve(mean):
    b = (80 * mean - 235 - Fraction(7, 2) * 30) / 2
    n = (30 - b, 15, 10, 20, b, 5)
    return sum(k * abs(x - mean) for k, x in zip(n, AGES)) / 80


def check(mean):
    for a in range(31):
        data = [x for k, x in zip((a, 15, 10, 20, 30 - a, 5), AGES) for _ in range(k)]
        if len(data) == 80 and sum(data) == 80 * mean:
            return sum(abs(x - mean) for x in data) / 80
    return None
