"""ข้อ 7 — ร้อยละ 21 of 725 is 0.21 × 725 = 152.25 (option 3). The answer is the value of that expression. ``check`` adds p hundredths of the base one by one."""

from fractions import Fraction

PARAMS = {'base': 725, 'p': 21}
ANSWER = 152.25
VARIANTS = [{'p': 36}, {'base': 840}, {'base': 365, 'p': 14}]


def solve(base=725, p=21):
    v = Fraction(base * p, 100)
    return int(v) if v.denominator == 1 else float(v)


def check(base=725, p=21):
    v = Fraction(0)
    for _ in range(p):
        v += Fraction(base, 100)
    return int(v) if v.denominator == 1 else float(v)
