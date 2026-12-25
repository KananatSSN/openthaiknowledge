"""ข้อ 3 — dividing by |x − 1|: |x + 2| ≤ |x − 3|, so x ≤ ½ and a = ½. 4a/3 = 2/3 is not even; 5/a = 10 is.

``c`` is the 3, the second root on the right. The answer is (ก, ข). ``check`` tests halves in the printed inequality."""
from fractions import Fraction

PARAMS = {'c': 3}
ANSWER = (False, True)
VARIANTS = [{'c': 5}, {'c': 12}, {'c': 8}]


def even(v):
    return v.denominator == 1 and v.numerator % 2 == 0


def solve(c):
    a = Fraction(c - 2, 2)
    return even(4 * a / 3), even(5 / a)


def check(c):
    X = [Fraction(k, 2) for k in range(-100, 101)]
    a = max(x for x in X if abs(x * x + x - 2) <= abs(x * x - (1 + c) * x + c) and x != 1)
    return even(4 * a / 3), even(5 / a)
