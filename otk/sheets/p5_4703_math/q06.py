"""ข้อ 6 — a rhombus of side 6.5 cm has perimeter 26 cm (option 4).

The answer is the perimeter: 2 × (a + b). ``check`` walks the four sides, round by round."""

from fractions import Fraction

PARAMS = {'a': 6.5, 'b': 6.5, 'rounds': 1}
ANSWER = 26
VARIANTS = [{'a': 7.5, 'b': 7.5}, {'a': 9, 'b': 9}, {'a': 4.2, 'b': 4.2}]


def solve(a=6.5, b=6.5, rounds=1):
    v = 2 * (Fraction(str(a)) + Fraction(str(b))) * rounds
    return int(v) if v.denominator == 1 else float(v)


def check(a=6.5, b=6.5, rounds=1):
    v = Fraction(0)
    for _ in range(rounds):
        for s in (a, b, a, b):
            v += Fraction(str(s))
    return int(v) if v.denominator == 1 else float(v)
