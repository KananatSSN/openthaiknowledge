"""ข้อ 24 — Both roots exist only for |x| = 2013, and x = 2013 makes the denominator 0; x = −2013 gives y = 0, neither positive nor negative.

``check`` tries whole numbers and halves; n is the 2013 and add a number added to the numerator."""
from fractions import Fraction

PARAMS = {'n': 2013, 'add': 0}
ANSWER = 0
VARIANTS = [{'n': 2013, 'add': 1}]


def solve(n=2013, add=0):
    return Fraction(add, 2 * n)


def check(n=2013, add=0):
    values = set()
    for k in range(-2 * n - 10, 2 * n + 11):
        x = Fraction(k, 2)
        if abs(x) - n >= 0 and n - abs(x) >= 0 and x != n:
            values.add((abs(x) - n + add) / abs(n - x))
    return values.pop() if len(values) == 1 else None

