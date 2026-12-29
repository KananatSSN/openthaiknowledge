"""ข้อ 39 — Equal means: (4·9 + 6·4)/10 = 6, and adding 2 years changes nothing.

``check`` builds two families and ages them."""
from math import sqrt

PARAMS = {'v': 9}
ANSWER = 6
VARIANTS = [{'v': 14}]


def solve(v=9):
    return (4 * v + 6 * 4) / 10


def check(v=9):
    r = sqrt(v)
    ages = [30 + s * r + 2 for s in (-1, -1, 1, 1)] + [30 + s * 2 + 2 for s in (-1, -1, -1, 1, 1, 1)]
    m = sum(ages) / 10
    return sum((a - m) ** 2 for a in ages) / 10
