"""ข้อ 36 — the total of 2543 is 340/1.19, so the index of 2545 is 1.19 · 360/340.

``check`` finds the 2543 total first."""
from fractions import Fraction as F

PARAMS = {'mid': (100, 115, 125), 'last': (105, 125, 130), 'index': F(119, 100)}
ANSWER = 1.26
VARIANTS = [{'last': (110, 125, 139)}, {'index': F(17, 10)}]


def solve(mid=(100, 115, 125), last=(105, 125, 130), index=F(119, 100)):
    return index * sum(last) / sum(mid)


def check(mid=(100, 115, 125), last=(105, 125, 130), index=F(119, 100)):
    base = next(F(k, 7 * 17) for k in range(1, 10 ** 6) if F(k, 7 * 17) * index == sum(mid))
    return sum(F(p) / base for p in last)
