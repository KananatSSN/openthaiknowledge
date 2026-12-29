"""ข้อ 39 — 0.2 + 0.067/(1 − 0.01) = 0.2 + 67/990 = 53/198.

``check`` adds terms."""
from fractions import Fraction as F

PARAMS = {'first': F(1, 5)}
ANSWER = F(53, 198)
VARIANTS = [{'first': F(1, 10)}]


def solve(first=F(1, 5)):
    return first + F(67, 1000) / (1 - F(1, 100))


def check(first=F(1, 5)):
    s, t = float(first), 0.067
    for _ in range(12):
        s += t
        t /= 100
    return s
