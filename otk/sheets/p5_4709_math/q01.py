"""ข้อ 1 — 85% of 60 questions is 51 (option 1).

The answer is p% of the base. ``check`` adds up p hundredths of the base one by one."""

from fractions import Fraction

PARAMS = {'base': 60, 'p': 85}
ANSWER = 51
VARIANTS = [{'p': 75}, {'base': 80}, {'base': 40, 'p': 65}]


def solve(base=60, p=85):
    v = Fraction(base * p, 100)
    return int(v) if v.denominator == 1 else float(v)


def check(base=60, p=85):
    v = Fraction(0)
    for _ in range(p):
        v += Fraction(base, 100)
    return int(v) if v.denominator == 1 else float(v)
