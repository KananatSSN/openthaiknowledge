"""ข้อ 8 — a 22 × 25 field measures 94 m round (option 4).

The answer is the perimeter: 2 × (a + b). ``check`` walks the four sides, round by round."""

from fractions import Fraction

PARAMS = {'a': 22, 'b': 25, 'rounds': 1}
ANSWER = 94
VARIANTS = [{'a': 20}, {'b': 30}, {'a': 18, 'b': 27}]


def solve(a=22, b=25, rounds=1):
    v = 2 * (Fraction(str(a)) + Fraction(str(b))) * rounds
    return int(v) if v.denominator == 1 else float(v)


def check(a=22, b=25, rounds=1):
    v = Fraction(0)
    for _ in range(rounds):
        for s in (a, b, a, b):
            v += Fraction(str(s))
    return int(v) if v.denominator == 1 else float(v)
