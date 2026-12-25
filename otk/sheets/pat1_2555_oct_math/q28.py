"""ข้อ 28 — tan(2 arctan ⅓) = ¾ and (¾ + 1/7)/(1 − 3/28) = 1, so the angle is 45° and sec² = 2.

``a`` and ``b`` are the 3 and 7. ``check`` multiplies complex numbers."""
from fractions import Fraction

PARAMS = {'a': 3, 'b': 7}
ANSWER = 2
VARIANTS = [{'a': 2}, {'b': 4}, {'a': 5, 'b': 2}]


def solve(a, b):
    t = Fraction(2 * a, a * a - 1)
    u = (t + Fraction(1, b)) / (1 - t / b)
    return 1 + u * u


def check(a, b):
    z = complex(a, 1) ** 2 * complex(b, 1)                # the arguments add
    return abs(z) ** 2 / z.real ** 2
