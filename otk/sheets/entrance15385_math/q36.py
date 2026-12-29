"""ข้อ 36 — (x + 1)/(x + 2) times (x² + x + 1)/(x + 1).

``check`` compares the options at several numbers."""
from fractions import Fraction as F

PARAMS = {'sign': 1}                            # f + I or f − I
ANSWER = '4'
VARIANTS = [{'sign': -1}]


def solve(sign=1):
    # with − the top is 1 − x² − x, which is no option
    return '4' if sign > 0 else 'ไม่มี'


def check(sign=1):
    def f(x):
        return F(1) / (x + 1)
    left = {1, 2, 3, 4}
    for x in (F(1), F(2), F(7), F(-4)):
        v = f(f(x)) * (f(x) + sign * x)
        options = (1, (x + 1) ** 2 / (x + 2), ((x + 1) ** 2 + x) / (x + 2), ((x + 1) ** 2 - x) / (x + 2))
        left &= {i for i, o in enumerate(options, 1) if o == v}
    return ', '.join(map(str, sorted(left))) or 'ไม่มี'
