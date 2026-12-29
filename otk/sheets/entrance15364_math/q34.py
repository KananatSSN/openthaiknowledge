"""ข้อ 34 — x has variance 46 − 36 = 10, and the slope −1/2 multiplies it by 1/4.

``check`` measures the predicted costs."""
from fractions import Fraction as F

PARAMS = {'xs': (4, 2, 8, 10), 'm': F(-1, 2)}
ANSWER = 2.5
VARIANTS = [{'m': F(-1, 4)}, {'xs': (4, 2, 6, 8)}]


def solve(xs=(4, 2, 8, 10), m=F(-1, 2)):
    return m * m * (F(sum(x * x for x in xs), len(xs)) - F(sum(xs), len(xs)) ** 2)


def check(xs=(4, 2, 8, 10), m=F(-1, 2)):
    ys = [8 + m * x for x in xs]
    return F(sum((p - q) ** 2 for p in ys for q in ys), 2 * len(ys) ** 2)
