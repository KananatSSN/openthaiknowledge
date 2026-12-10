"""ข้อ 5 — an 18 × 28 cover measures 92 cm round (option 4).

The answer is the perimeter: 2 × (a + b). ``check`` walks the four sides, round by round."""

from fractions import Fraction

PARAMS = {'a': 18, 'b': 28, 'rounds': 1}
ANSWER = 92
VARIANTS = [{'a': 21}, {'b': 30}, {'a': 15, 'b': 22}]


def solve(a=18, b=28, rounds=1):
    v = 2 * (Fraction(str(a)) + Fraction(str(b))) * rounds
    return int(v) if v.denominator == 1 else float(v)


def check(a=18, b=28, rounds=1):
    v = Fraction(0)
    for _ in range(rounds):
        for s in (a, b, a, b):
            v += Fraction(str(s))
    return int(v) if v.denominator == 1 else float(v)
