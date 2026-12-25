"""ข้อ 22 — (a − 2)(b − 2) = 4: (3, 6), (4, 4), (6, 3), 3 of the 36 results.

The sum of the reciprocals is ``s``. ``check`` lists the results."""
from fractions import Fraction

PARAMS = {'s': Fraction(1, 2)}
ANSWER = Fraction(1, 12)
VARIANTS = [{'s': 1}, {'s': Fraction(1, 3)}, {'s': Fraction(2, 3)}]


def solve(s):
    s, hits = Fraction(s), 0
    for a in range(1, 7):
        rest = s - Fraction(1, a)                         # has to be 1/b
        hits += rest > 0 and rest.numerator == 1 and rest.denominator <= 6
    return Fraction(hits, 36)


def check(s):
    s = Fraction(s)
    good = [(a, b) for a in range(1, 7) for b in range(1, 7) if (a + b) * s.denominator == s.numerator * a * b]
    return Fraction(len(good), 36)
