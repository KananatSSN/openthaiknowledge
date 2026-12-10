"""ข้อ 2 — sides 8 and 12 inches give a perimeter of 40 inches (option 2).

The answer is the perimeter: 2 × (a + b). ``check`` walks the four sides, round by round."""

from fractions import Fraction

PARAMS = {'a': 8, 'b': 12, 'rounds': 1}
ANSWER = 40
VARIANTS = [{'a': 9}, {'b': 15}, {'a': 5, 'b': 7}]


def solve(a=8, b=12, rounds=1):
    v = 2 * (Fraction(str(a)) + Fraction(str(b))) * rounds
    return int(v) if v.denominator == 1 else float(v)


def check(a=8, b=12, rounds=1):
    v = Fraction(0)
    for _ in range(rounds):
        for s in (a, b, a, b):
            v += Fraction(str(s))
    return int(v) if v.denominator == 1 else float(v)
