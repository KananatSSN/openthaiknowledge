"""ข้อ 18 — min gives ⅓ + 1/6 + 1/9 and then 1/2ⁿ from n = 4 (⅛); max gives 1/3ⁿ for odd n (3/8) and 1/2ⁿ for even n (⅓). Together 13/9.

``m`` is the 3 of 1/(3n), which is not a power in print. ``check`` adds 200 terms."""
from fractions import Fraction

PARAMS = {'m': 3}
ANSWER = Fraction(13, 9)
VARIANTS = [{'m': 1}, {'m': 4}, {'m': 10}]


def solve(m):
    n, total = 1, Fraction(0)
    last = max((k for k in range(1, 60) if 2 ** k < m * k), default=0)
    while n <= last:
        total += min(Fraction(1, 2 ** n), Fraction(1, m * n))
        n += 1
    return total + Fraction(1, 2 ** last) + Fraction(3, 8) + Fraction(1, 3)


def check(m):
    return sum(min(0.5 ** n, 1 / (m * n)) + max((-0.5) ** n, 3.0 ** -n) for n in range(1, 201))
