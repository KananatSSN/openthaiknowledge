"""ข้อ 28 — A, B and C share out S, so outside A and C is B: 0.7 + 0.5 − 1 = 0.2.

``ab`` and ``bc`` are the 0.7 and 0.5. ``check`` shares out 100 outcomes."""
from fractions import Fraction

PARAMS = {'ab': Fraction(7, 10), 'bc': Fraction(1, 2)}
ANSWER = Fraction(1, 5)
VARIANTS = [{'ab': Fraction(9, 10)}, {'bc': Fraction(3, 10)}, {'ab': Fraction(3, 4), 'bc': Fraction(4, 5)}]


def solve(ab, bc):
    return ab + bc - 1


def check(ab, bc):
    for b in range(101):
        a, c = 100 * ab - b, 100 * bc - b
        if a >= 0 and c >= 0 and a + b + c == 100:
            return Fraction(b, 100)
    return None
