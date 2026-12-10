"""ข้อ 17 — a 35 × 80 window measures 230 cm round (option 4).

The answer is the perimeter: 2 × (a + b). ``check`` walks the four sides, round by round."""

from fractions import Fraction

PARAMS = {'a': 35, 'b': 80, 'rounds': 1}
ANSWER = 230
VARIANTS = [{'a': 40}, {'b': 95}, {'a': 25, 'b': 60}]


def solve(a=35, b=80, rounds=1):
    v = 2 * (Fraction(str(a)) + Fraction(str(b))) * rounds
    return int(v) if v.denominator == 1 else float(v)


def check(a=35, b=80, rounds=1):
    v = Fraction(0)
    for _ in range(rounds):
        for s in (a, b, a, b):
            v += Fraction(str(s))
    return int(v) if v.denominator == 1 else float(v)
