"""ข้อ 28 — with r = ½ the sum S satisfies S = r + rS + r²S, so S = ½/(1 − ½ − ¼) = 2.

``r`` is the ½. ``check`` adds the terms."""
from fractions import Fraction

PARAMS = {'r': Fraction(1, 2)}
ANSWER = 2
VARIANTS = [{'r': Fraction(1, 3)}, {'r': Fraction(1, 10)}, {'r': Fraction(-1, 2)}]


def solve(r):
    return r / (1 - r - r * r)


def check(r):
    a, b, power, total = 1, 1, float(r), 0
    for _ in range(400):
        total += a * power
        a, b, power = b, a + b, power * r
    return total
