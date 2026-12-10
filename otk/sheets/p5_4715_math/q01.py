"""ข้อ 1 — a 155 × 35 parallelogram has perimeter 380 cm (option 3).

The answer is the perimeter: 2 × (a + b). ``check`` walks the four sides, round by round."""

from fractions import Fraction

PARAMS = {'a': 155, 'b': 35, 'rounds': 1}
ANSWER = 380
VARIANTS = [{'a': 120}, {'b': 45}, {'a': 84, 'b': 26}]


def solve(a=155, b=35, rounds=1):
    v = 2 * (Fraction(str(a)) + Fraction(str(b))) * rounds
    return int(v) if v.denominator == 1 else float(v)


def check(a=155, b=35, rounds=1):
    v = Fraction(0)
    for _ in range(rounds):
        for s in (a, b, a, b):
            v += Fraction(str(s))
    return int(v) if v.denominator == 1 else float(v)
