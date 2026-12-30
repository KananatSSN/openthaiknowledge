"""ข้อ 7 — The whole parts are 1, 2, 2, 2: −1 + 1 + 1 + 1 = 2.

``check`` finds whole parts from squares; last is the number under the last root."""
from math import floor, sqrt

PARAMS = {'last': 4}
ANSWER = 2
VARIANTS = [{'last': 9}]


def solve(last=4):
    return sum((-1) ** floor(sqrt(v)) for v in (2, 5, 6, last))


def check(last=4):
    return sum(1 if sum(k * k <= v for k in range(1, 50)) % 2 == 0 else -1 for v in (2, 5, 6, last))
