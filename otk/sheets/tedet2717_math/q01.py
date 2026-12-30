"""ข้อ 1 — 75/100 = 3/4.

``check`` tries the denominators; h is the number of hundredths."""
from math import gcd

PARAMS = {'h': 75}
ANSWER = 3
VARIANTS = [{'h': 35}]


def solve(h=75):
    return h // gcd(h, 100)


def check(h=75):
    return next(h * d // 100 for d in range(1, 101) if h * d % 100 == 0)

