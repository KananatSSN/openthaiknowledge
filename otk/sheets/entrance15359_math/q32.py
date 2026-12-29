"""ข้อ 32 — no 9: 8·9·9 = 648 numbers; of these 7·8·8 = 448 have no 8 either; 200 of 900.

``n`` is the number of digits. ``check`` looks at every number."""
from fractions import Fraction

PARAMS = {'n': 3}
ANSWER = Fraction(2, 9)
VARIANTS = [{'n': 2}, {'n': 4}]


def solve(n=3):
    return Fraction(8 * 9 ** (n - 1) - 7 * 8 ** (n - 1), 9 * 10 ** (n - 1))


def check(n=3):
    numbers = range(10 ** (n - 1), 10 ** n)
    return Fraction(sum('8' in str(k) and '9' not in str(k) for k in numbers), len(numbers))
