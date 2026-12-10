"""ข้อ 6 — 48% of 350 is 48/100 × 350 = 168 (option 3).

The answer is p% of the base. ``check`` adds up p hundredths of the base one by one."""

from fractions import Fraction

PARAMS = {'base': 350, 'p': 48}
ANSWER = 168
VARIANTS = [{'p': 36}, {'base': 450}, {'base': 275, 'p': 12}]


def solve(base=350, p=48):
    v = Fraction(base * p, 100)
    return int(v) if v.denominator == 1 else float(v)


def check(base=350, p=48):
    v = Fraction(0)
    for _ in range(p):
        v += Fraction(base, 100)
    return int(v) if v.denominator == 1 else float(v)
