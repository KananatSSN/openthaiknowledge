"""ข้อ 1 — 80% of last week's 900 kg is 720 kg (option 3).

The answer is p% of the base. ``check`` adds up p hundredths of the base one by one."""

from fractions import Fraction

PARAMS = {'base': 900, 'p': 80}
ANSWER = 720
VARIANTS = [{'p': 70}, {'base': 650}, {'base': 1200, 'p': 45}]


def solve(base=900, p=80):
    v = Fraction(base * p, 100)
    return int(v) if v.denominator == 1 else float(v)


def check(base=900, p=80):
    v = Fraction(0)
    for _ in range(p):
        v += Fraction(base, 100)
    return int(v) if v.denominator == 1 else float(v)
