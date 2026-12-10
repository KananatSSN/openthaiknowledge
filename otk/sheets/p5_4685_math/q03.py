"""ข้อ 3 — 30% of 630 duck eggs is 189 (option 1).

The answer is p% of the base. ``check`` adds up p hundredths of the base one by one."""

from fractions import Fraction

PARAMS = {'base': 630, 'p': 30}
ANSWER = 189
VARIANTS = [{'p': 40}, {'base': 450}, {'base': 820, 'p': 25}]


def solve(base=630, p=30):
    v = Fraction(base * p, 100)
    return int(v) if v.denominator == 1 else float(v)


def check(base=630, p=30):
    v = Fraction(0)
    for _ in range(p):
        v += Fraction(base, 100)
    return int(v) if v.denominator == 1 else float(v)
