"""ข้อ 17 — −3 = g(2), so f(−3) = (1 − 4)/4.

``check`` builds f from the pairs of g."""
from fractions import Fraction as F

PARAMS = {'at': -3}
ANSWER = -0.75
VARIANTS = [{'at': 3}, {'at': F(1, 2)}]


def solve(at=-3):
    x = {F(1, 2): -3, 3: 1, -3: 2}[at]
    return F(1 - x * x, x * x)


def check(at=-3):
    f = {}
    for x, y in ((-3, F(1, 2)), (1, F(3)), (2, F(-3))):
        f[y] = 1 / F(x) ** 2 - 1
    return f[F(at)]
