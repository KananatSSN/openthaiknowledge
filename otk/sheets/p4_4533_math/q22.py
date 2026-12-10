"""ข้อ 22 — a square lid of side 25 cm has perimeter 100 cm.

The answer is the perimeter: 2 × (a + b). ``check`` walks the four sides, round by round."""

from fractions import Fraction

PARAMS = {'a': 25, 'b': 25, 'rounds': 1}
ANSWER = 100
VARIANTS = [{'a': 30, 'b': 30}, {'a': 18, 'b': 18}, {'a': 42, 'b': 42}]


def solve(a=25, b=25, rounds=1):
    v = 2 * (Fraction(str(a)) + Fraction(str(b))) * rounds
    return int(v) if v.denominator == 1 else float(v)


def check(a=25, b=25, rounds=1):
    v = Fraction(0)
    for _ in range(rounds):
        for s in (a, b, a, b):
            v += Fraction(str(s))
    return int(v) if v.denominator == 1 else float(v)
