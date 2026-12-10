"""ข้อ 7 — a 90 × 160 table measures 500 cm round (option 2).

The answer is the perimeter: 2 × (a + b). ``check`` walks the four sides, round by round."""

from fractions import Fraction

PARAMS = {'a': 90, 'b': 160, 'rounds': 1}
ANSWER = 500
VARIANTS = [{'a': 80}, {'b': 150}, {'a': 75, 'b': 120}]


def solve(a=90, b=160, rounds=1):
    v = 2 * (Fraction(str(a)) + Fraction(str(b))) * rounds
    return int(v) if v.denominator == 1 else float(v)


def check(a=90, b=160, rounds=1):
    v = Fraction(0)
    for _ in range(rounds):
        for s in (a, b, a, b):
            v += Fraction(str(s))
    return int(v) if v.denominator == 1 else float(v)
