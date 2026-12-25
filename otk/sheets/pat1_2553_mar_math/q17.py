"""ข้อ 17 — 3·1/(1 − ¾) + 2·1/(1 − ½) − 2·1/(1 − ¼) = 12 + 4 − 8/3 = 40/3.

The − 2 is −``c``. ``check`` adds the terms."""
from fractions import Fraction

PARAMS = {'c': 2}
ANSWER = Fraction(40, 3)
VARIANTS = [{'c': 0}, {'c': 3}, {'c': -6}]


def solve(c):
    return 16 - Fraction(4 * c, 3)


def check(c):
    return float(sum(Fraction(3 ** n + 2 ** n - c, 4 ** (n - 1)) for n in range(1, 150)))
