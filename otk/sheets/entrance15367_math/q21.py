"""ข้อ 21 — x³ − 3x² < 2 − 3x is (x − 1)³ < 1, so x < 2.

``check`` tests tenths in the exponents."""
from fractions import Fraction as F

PARAMS = {'p': F(2, 3)}
ANSWER = '4'
VARIANTS = [{'p': F(9, 1)}]


def solve(p=F(2, 3)):
    # (x − 1)³ < 3p − 1: everything below 1 + ∛(3p − 1); only options 2 and 3 stop on the left
    top = 1 + round(float(3 * p - 1) ** (1 / 3), 9)
    return '4' if top <= 2 else 'ไม่มี'


def check(p=F(2, 3)):
    xs = [F(k, 10) for k in range(-1500, 1501)]
    good = [x for x in xs if x * x * (x - 3) < 3 * (p - x)]
    options = (lambda x: x > 1, lambda x: -2 < x < 100, lambda x: -10 < x < 10, lambda x: x < 2)
    return ', '.join(str(i) for i, o in enumerate(options, 1) if all(o(x) for x in good)) or 'ไม่มี'
