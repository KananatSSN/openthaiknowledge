"""ข้อ 2 — g(x) = (3x − 2)/(x − 1) − 3 = 1/(x − 1), so 5 = 1/(x − 1).

``check`` tries fractions in f(g(x)) = 5 + 3."""
from fractions import Fraction as F

PARAMS = {'c': 3, 'y': 5}
ANSWER = 1.2
VARIANTS = [{'y': 4}, {'c': 1}]


def solve(c=3, y=5):
    # 3x − 2 = (y + c)(x − 1)
    t = y + c
    return F(t - 2, t - 3)


def check(c=3, y=5):
    return next(F(p, q) for q in range(1, 60) for p in range(-200, 201)
                if p != q and (F(3 * p, q) - 2) / (F(p, q) - 1) == y + c)
