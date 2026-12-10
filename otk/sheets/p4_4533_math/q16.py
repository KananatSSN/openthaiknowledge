"""ข้อ 16 — a square of side 100 m measures 400 m round (option 3).

The answer is the perimeter: 2 × (a + b). ``check`` walks the four sides, round by round."""

from fractions import Fraction

PARAMS = {'a': 100, 'b': 100, 'rounds': 1}
ANSWER = 400
VARIANTS = [{'a': 75, 'b': 75}, {'a': 120, 'b': 120}, {'a': 48, 'b': 48}]


def solve(a=100, b=100, rounds=1):
    v = 2 * (Fraction(str(a)) + Fraction(str(b))) * rounds
    return int(v) if v.denominator == 1 else float(v)


def check(a=100, b=100, rounds=1):
    v = Fraction(0)
    for _ in range(rounds):
        for s in (a, b, a, b):
            v += Fraction(str(s))
    return int(v) if v.denominator == 1 else float(v)
