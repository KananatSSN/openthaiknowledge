"""ข้อ 36 — s = 2m/7 and m + 3s = 65 give m = 35, s = 10; 35 + 1.9 · 10.

``check`` tries whole means."""
from fractions import Fraction as F

PARAMS = {'cv': F(2, 7), 'x': 65, 'z': 3, 'w': F(19, 10)}
ANSWER = 54
VARIANTS = [{'w': F(3, 2)}, {'x': 52}]


def solve(cv=F(2, 7), x=65, z=3, w=F(19, 10)):
    m = x / (1 + z * cv)
    return m * (1 + w * cv)


def check(cv=F(2, 7), x=65, z=3, w=F(19, 10)):
    m = next(m for m in range(1, 200) if (x - m) == z * cv * m)
    return m + w * cv * m
