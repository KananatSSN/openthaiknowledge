"""ข้อ 13 — 20% of 8,600 baht is 1,720 baht (option 1).

The answer is p% of the base. ``check`` adds up p hundredths of the base one by one."""

from fractions import Fraction

PARAMS = {'base': 8600, 'p': 20}
ANSWER = 1720
VARIANTS = [{'p': 35}, {'base': 9200}, {'base': 6500, 'p': 12}]


def solve(base=8600, p=20):
    v = Fraction(base * p, 100)
    return int(v) if v.denominator == 1 else float(v)


def check(base=8600, p=20):
    v = Fraction(0)
    for _ in range(p):
        v += Fraction(base, 100)
    return int(v) if v.denominator == 1 else float(v)
