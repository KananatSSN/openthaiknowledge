"""ข้อ 2 — a square of side 8.6 cm has perimeter 34.4 cm (option 4).

The answer is the perimeter: 2 × (a + b). ``check`` walks the four sides, round by round."""

from fractions import Fraction

PARAMS = {'a': 8.6, 'b': 8.6, 'rounds': 1}
ANSWER = 34.4
VARIANTS = [{'a': 7.5, 'b': 7.5}, {'a': 12, 'b': 12}, {'a': 9.3, 'b': 9.3}]


def solve(a=8.6, b=8.6, rounds=1):
    v = 2 * (Fraction(str(a)) + Fraction(str(b))) * rounds
    return int(v) if v.denominator == 1 else float(v)


def check(a=8.6, b=8.6, rounds=1):
    v = Fraction(0)
    for _ in range(rounds):
        for s in (a, b, a, b):
            v += Fraction(str(s))
    return int(v) if v.denominator == 1 else float(v)
