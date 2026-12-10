"""ข้อ 6 — (79 − 35) × 1/2 = 22 cm (option 3).

The answer is each leg. The item asks for the way to compute it; the answer records the value of the keyed expression. ``check`` tries legs."""

from fractions import Fraction

PARAMS = {'P': 79, 'base': 35}
ANSWER = 22
VARIANTS = [{'P': 85}, {'base': 41}, {'P': 30, 'base': 10}]


def solve(P=79, base=35):
    v = Fraction(P - base, 2)
    return int(v) if v.denominator == 1 else float(v)


def check(P=79, base=35):
    for k in range(1, 100000):
        if 2 * k + base == P:
            return k
    return (P - base) / 2
