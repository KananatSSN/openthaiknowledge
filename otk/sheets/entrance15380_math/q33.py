"""ข้อ 33 — Q₃ − Q₁ = 9 and Q₃ + Q₁ = 9/0.3 = 30.

``check`` tries tenths for Q₁."""
from fractions import Fraction as F

PARAMS = {'qd': F(9, 2), 'coef': F(3, 10)}
ANSWER = '10.5, 19.5'
VARIANTS = [{'coef': F(1, 4)}, {'qd': 6}]


def solve(qd=F(9, 2), coef=F(3, 10)):
    middle = qd / coef
    return f'{float(middle - qd):g}, {float(middle + qd):g}'


def check(qd=F(9, 2), coef=F(3, 10)):
    q1 = next(F(k, 10) for k in range(1, 2000) if 2 * qd / (2 * F(k, 10) + 2 * qd) == coef)
    return f'{float(q1):g}, {float(q1 + 2 * qd):g}'
