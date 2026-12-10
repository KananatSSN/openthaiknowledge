"""ข้อ 8 — a rhombus of side 16 cm has perimeter 64 cm (option 4).

The answer is the perimeter: 2 × (a + b). ``check`` walks the four sides, round by round."""

from fractions import Fraction

PARAMS = {'a': 16, 'b': 16, 'rounds': 1}
ANSWER = 64
VARIANTS = [{'a': 13, 'b': 13}, {'a': 21, 'b': 21}, {'a': 8.5, 'b': 8.5}]


def solve(a=16, b=16, rounds=1):
    v = 2 * (Fraction(str(a)) + Fraction(str(b))) * rounds
    return int(v) if v.denominator == 1 else float(v)


def check(a=16, b=16, rounds=1):
    v = Fraction(0)
    for _ in range(rounds):
        for s in (a, b, a, b):
            v += Fraction(str(s))
    return int(v) if v.denominator == 1 else float(v)
