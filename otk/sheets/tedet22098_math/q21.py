"""ข้อ 21 — lcm(140, 315) = 1260 s = 21 min 0 s.

``check`` lets both go round; j is Jenny's time in seconds."""
from math import gcd

PARAMS = {'j': 140}
ANSWER = 21
VARIANTS = [{'j': 126}]


def solve(j=140):
    t = j * 315 // gcd(j, 315)
    return t // 60 + t % 60


def check(j=140):
    a, b = j, 315
    while a != b:
        if a < b:
            a += j
        else:
            b += 315
    return sum(divmod(a, 60))

