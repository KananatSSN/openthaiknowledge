"""ข้อ 12 — A = (−1, 1) and B = (−2, 0).

``check`` tests twentieths and reads the ends off."""
from fractions import Fraction as F

PARAMS = {'k': 2}                               # 1/|x + 1| > 1/k
ANSWER = '(-1, 0)'
VARIANTS = [{'k': F(1, 2)}]


def solve(k=2):
    return f'(-1, {min(F(0), k - 1)})'


def check(k=2):
    good = [F(i, 20) for i in range(-100, 101) if F(i, 20) != -1 and abs(F(i, 20) - 1) <= 2
            and 1 / abs(F(i, 20) + 1) > F(1) / k and F(i, 20) ** 2 + 2 * F(i, 20) < 0]
    return f'({good[0] - F(1, 20)}, {good[-1] + F(1, 20)})'
