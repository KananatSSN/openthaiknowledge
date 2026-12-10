"""ข้อ 3 — a 120 × 60 parallelogram has perimeter 360 cm (option 4).

The answer is the perimeter: 2 × (a + b). ``check`` walks the four sides, round by round."""

from fractions import Fraction

PARAMS = {'a': 120, 'b': 60, 'rounds': 1}
ANSWER = 360
VARIANTS = [{'a': 100}, {'b': 45}, {'a': 85, 'b': 40}]


def solve(a=120, b=60, rounds=1):
    v = 2 * (Fraction(str(a)) + Fraction(str(b))) * rounds
    return int(v) if v.denominator == 1 else float(v)


def check(a=120, b=60, rounds=1):
    v = Fraction(0)
    for _ in range(rounds):
        for s in (a, b, a, b):
            v += Fraction(str(s))
    return int(v) if v.denominator == 1 else float(v)
