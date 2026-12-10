"""ข้อ 21 — sides 16 and 24 cm give a perimeter of 80 cm.

The answer is the perimeter: 2 × (a + b). ``check`` walks the four sides, round by round."""

from fractions import Fraction

PARAMS = {'a': 16, 'b': 24, 'rounds': 1}
ANSWER = 80
VARIANTS = [{'a': 18}, {'b': 30}, {'a': 11, 'b': 19}]


def solve(a=16, b=24, rounds=1):
    v = 2 * (Fraction(str(a)) + Fraction(str(b))) * rounds
    return int(v) if v.denominator == 1 else float(v)


def check(a=16, b=24, rounds=1):
    v = Fraction(0)
    for _ in range(rounds):
        for s in (a, b, a, b):
            v += Fraction(str(s))
    return int(v) if v.denominator == 1 else float(v)
