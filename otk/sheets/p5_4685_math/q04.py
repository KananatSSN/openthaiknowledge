"""ข้อ 4 — 45% of 820 trees is 369 mango trees (option 4).

The answer is p% of the base. ``check`` adds up p hundredths of the base one by one."""

from fractions import Fraction

PARAMS = {'base': 820, 'p': 45}
ANSWER = 369
VARIANTS = [{'p': 35}, {'base': 640}, {'base': 900, 'p': 22}]


def solve(base=820, p=45):
    v = Fraction(base * p, 100)
    return int(v) if v.denominator == 1 else float(v)


def check(base=820, p=45):
    v = Fraction(0)
    for _ in range(p):
        v += Fraction(base, 100)
    return int(v) if v.denominator == 1 else float(v)
