"""ข้อ 20 — a 20 × 7 rectangle has perimeter 54 cm (option 3).

The answer is the perimeter: 2 × (a + b). ``check`` walks the four sides, round by round."""

from fractions import Fraction

PARAMS = {'a': 20, 'b': 7, 'rounds': 1}
ANSWER = 54
VARIANTS = [{'a': 25}, {'b': 9}, {'a': 13, 'b': 4}]


def solve(a=20, b=7, rounds=1):
    v = 2 * (Fraction(str(a)) + Fraction(str(b))) * rounds
    return int(v) if v.denominator == 1 else float(v)


def check(a=20, b=7, rounds=1):
    v = Fraction(0)
    for _ in range(rounds):
        for s in (a, b, a, b):
            v += Fraction(str(s))
    return int(v) if v.denominator == 1 else float(v)
