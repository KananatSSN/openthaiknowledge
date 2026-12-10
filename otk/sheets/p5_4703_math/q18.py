"""ข้อ 18 — fifteen laps of a rhombus with side 45 m cover 2,700 m (option 3).

The answer is the distance: 2 × (a + b) times the number of rounds. ``check`` walks the four sides, round by round."""

from fractions import Fraction

PARAMS = {'a': 45, 'b': 45, 'rounds': 15}
ANSWER = 2700
VARIANTS = [{'rounds': 12}, {'a': 50, 'b': 50}, {'a': 32, 'b': 32, 'rounds': 8}]


def solve(a=45, b=45, rounds=15):
    v = 2 * (Fraction(str(a)) + Fraction(str(b))) * rounds
    return int(v) if v.denominator == 1 else float(v)


def check(a=45, b=45, rounds=15):
    v = Fraction(0)
    for _ in range(rounds):
        for s in (a, b, a, b):
            v += Fraction(str(s))
    return int(v) if v.denominator == 1 else float(v)
