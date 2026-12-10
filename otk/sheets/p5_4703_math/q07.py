"""ข้อ 7 — sides 52.5 and 35 give 175 cm round (option 1).

The answer is the perimeter: 2 × (a + b). ``check`` walks the four sides, round by round."""

from fractions import Fraction

PARAMS = {'a': 52.5, 'b': 35, 'rounds': 1}
ANSWER = 175
VARIANTS = [{'a': 48.5}, {'b': 30}, {'a': 40, 'b': 27.5}]


def solve(a=52.5, b=35, rounds=1):
    v = 2 * (Fraction(str(a)) + Fraction(str(b))) * rounds
    return int(v) if v.denominator == 1 else float(v)


def check(a=52.5, b=35, rounds=1):
    v = Fraction(0)
    for _ in range(rounds):
        for s in (a, b, a, b):
            v += Fraction(str(s))
    return int(v) if v.denominator == 1 else float(v)
