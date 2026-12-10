"""ข้อ 22 — three rounds of a 19 × 25.5 parallelogram need 267 m of wire.

The answer is the wire needed: 2 × (a + b) times the number of rounds. ``check`` walks the four sides, round by round."""

from fractions import Fraction

PARAMS = {'a': 19, 'b': 25.5, 'rounds': 3}
ANSWER = 267
VARIANTS = [{'rounds': 4}, {'a': 22}, {'a': 15, 'b': 30.5, 'rounds': 2}]


def solve(a=19, b=25.5, rounds=3):
    v = 2 * (Fraction(str(a)) + Fraction(str(b))) * rounds
    return int(v) if v.denominator == 1 else float(v)


def check(a=19, b=25.5, rounds=3):
    v = Fraction(0)
    for _ in range(rounds):
        for s in (a, b, a, b):
            v += Fraction(str(s))
    return int(v) if v.denominator == 1 else float(v)
