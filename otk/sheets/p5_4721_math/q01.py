"""ข้อ 1 — 30% of 310 machines is 93 (option 3).

The answer is p% of the base. ``check`` adds up p hundredths of the base one by one."""

from fractions import Fraction

PARAMS = {'base': 310, 'p': 30}
ANSWER = 93
VARIANTS = [{'p': 40}, {'base': 450}, {'base': 520, 'p': 15}]


def solve(base=310, p=30):
    v = Fraction(base * p, 100)
    return int(v) if v.denominator == 1 else float(v)


def check(base=310, p=30):
    v = Fraction(0)
    for _ in range(p):
        v += Fraction(base, 100)
    return int(v) if v.denominator == 1 else float(v)
