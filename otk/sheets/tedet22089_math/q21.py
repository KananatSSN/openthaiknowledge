"""ข้อ 21 — The largest common weight is 3.6 g.

``check`` tries weights in tenths of a gram; w lists ten times the weights."""
from math import gcd

PARAMS = {'w': (216, 324, 360, 468)}
ANSWER = 360
VARIANTS = [{'w': (216, 324, 360, 450)}]


def solve(w=(216, 324, 360, 468)):
    return 10 * gcd(*w)


def check(w=(216, 324, 360, 468)):
    return max(100 * t // 10 for t in range(1, min(w) + 1) if all(x % t == 0 for x in w))

