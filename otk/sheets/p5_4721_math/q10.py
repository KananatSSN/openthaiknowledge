"""ข้อ 10 — 35% of 201,500 baht is 70,525 baht (option 1).

The answer is p% of the base. ``check`` adds up p hundredths of the base one by one."""

from fractions import Fraction

PARAMS = {'base': 201500, 'p': 35}
ANSWER = 70525
VARIANTS = [{'p': 25}, {'base': 184000}, {'base': 96400, 'p': 15}]


def solve(base=201500, p=35):
    v = Fraction(base * p, 100)
    return int(v) if v.denominator == 1 else float(v)


def check(base=201500, p=35):
    v = Fraction(0)
    for _ in range(p):
        v += Fraction(base, 100)
    return int(v) if v.denominator == 1 else float(v)
