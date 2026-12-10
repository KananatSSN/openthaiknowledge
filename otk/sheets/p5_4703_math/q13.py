"""ข้อ 13 — nine laps of a rhombus with side 34.7 m cover 1,249.2 m (option 4).

The answer is the distance: 2 × (a + b) times the number of rounds. ``check`` walks the four sides, round by round."""

from fractions import Fraction

PARAMS = {'a': 34.7, 'b': 34.7, 'rounds': 9}
ANSWER = 1249.2
VARIANTS = [{'rounds': 7}, {'a': 40.5, 'b': 40.5}, {'a': 25.2, 'b': 25.2, 'rounds': 5}]


def solve(a=34.7, b=34.7, rounds=9):
    v = 2 * (Fraction(str(a)) + Fraction(str(b))) * rounds
    return int(v) if v.denominator == 1 else float(v)


def check(a=34.7, b=34.7, rounds=9):
    v = Fraction(0)
    for _ in range(rounds):
        for s in (a, b, a, b):
            v += Fraction(str(s))
    return int(v) if v.denominator == 1 else float(v)
