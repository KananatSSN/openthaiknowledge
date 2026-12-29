"""ข้อ 10 — The frequencies are 3, 4, 10, 2, 1: (6 + 28 + 120 + 34 + 22)/20 = 10.5.

``check`` codes the classes from 12."""
from fractions import Fraction as F

PARAMS = {'cum': (3, 7, 17, 19, 20)}
ANSWER = 10.5
VARIANTS = [{'cum': (3, 7, 12, 19, 20)}]


def solve(cum=(3, 7, 17, 19, 20)):
    f = [b - a for a, b in zip((0,) + cum, cum)]
    return F(sum(n * m for n, m in zip(f, (2, 7, 12, 17, 22))), cum[-1])


def check(cum=(3, 7, 17, 19, 20)):
    # each class below the top one takes 5 marks away from everybody counted so far
    return 22 - F(5 * sum(cum[:-1]), cum[-1])
