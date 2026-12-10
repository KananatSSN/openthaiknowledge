"""ข้อ 30 — the third pipe alone takes 18 h (1/3 − 1/6 − 1/9 = 1/18); with the first pipe, 1/6 + 1/18 = 2/9: 4 h 30 min.

The answer is the time in minutes. ``check`` fills minute by minute."""

from fractions import Fraction

PARAMS = {'t1': 6, 't2': 9, 'all': 3}
ANSWER = 270
VARIANTS = [{'all': 4}, {'t2': 18}, {'t1': 4, 't2': 12, 'all': 2}]


def solve(t1=6, t2=9, all=3):
    r3 = Fraction(1, all) - Fraction(1, t1) - Fraction(1, t2)
    v = 60 / (Fraction(1, t1) + r3)
    return int(v) if v.denominator == 1 else float(v)


def check(t1=6, t2=9, all=3):
    r3 = 1 / all - 1 / t1 - 1 / t2
    rate = (1 / t1 + r3) / 60
    m, f = 0, 0.0
    while f < 1 - 1e-9:
        f += rate
        m += 1
    return m if abs(m * rate - 1) < 1e-9 else 60 / (1 / t1 + r3)
