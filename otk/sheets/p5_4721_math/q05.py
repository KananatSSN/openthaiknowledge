"""ข้อ 5 — 45% of an 18,500-baht salary is 8,325 baht (option 4).

The answer is p% of the base. ``check`` adds up p hundredths of the base one by one."""

from fractions import Fraction

PARAMS = {'base': 18500, 'p': 45}
ANSWER = 8325
VARIANTS = [{'p': 35}, {'base': 22000}, {'base': 15400, 'p': 25}]


def solve(base=18500, p=45):
    v = Fraction(base * p, 100)
    return int(v) if v.denominator == 1 else float(v)


def check(base=18500, p=45):
    v = Fraction(0)
    for _ in range(p):
        v += Fraction(base, 100)
    return int(v) if v.denominator == 1 else float(v)
