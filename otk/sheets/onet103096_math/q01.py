"""ข้อ 1 — 4/√5 < 5, so the value is 5 − 4/√5 + √5 − 1/√5 = 5 − 5/√5 + √5 = 5.

``check`` evaluates the expression with decimals."""
import math
from decimal import Decimal

PARAMS = {'n': 5, 'top': 4, 'c': 5}
ANSWER = 5
VARIANTS = [{'c': 7}, {'n': 3, 'top': 2}, {'top': 20}]


def solve(n=5, top=4, c=5):
    # write everything over √n: the sign inside the bars decides
    r = math.sqrt(n)
    return (c - top / r if top * top < c * c * n else top / r - c) + (n - 1) / r


def check(n=5, top=4, c=5):
    r = Decimal(n).sqrt()
    return float(abs(top / r - c) + r - 1 / r)
