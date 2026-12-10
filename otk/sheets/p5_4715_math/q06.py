"""ข้อ 6 — a rhombus of side 7.2 cm has perimeter 28.8 cm (option 3).

The answer is the perimeter: 2 × (a + b). ``check`` walks the four sides, round by round."""

from fractions import Fraction

PARAMS = {'a': 7.2, 'b': 7.2, 'rounds': 1}
ANSWER = 28.8
VARIANTS = [{'a': 6.5, 'b': 6.5}, {'a': 9.3, 'b': 9.3}, {'a': 12, 'b': 12}]


def solve(a=7.2, b=7.2, rounds=1):
    v = 2 * (Fraction(str(a)) + Fraction(str(b))) * rounds
    return int(v) if v.denominator == 1 else float(v)


def check(a=7.2, b=7.2, rounds=1):
    v = Fraction(0)
    for _ in range(rounds):
        for s in (a, b, a, b):
            v += Fraction(str(s))
    return int(v) if v.denominator == 1 else float(v)
