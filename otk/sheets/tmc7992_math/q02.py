"""ข้อ 2 — log to the base b²⁵ of a⁶⁵ is (65/25) · 10 = 26, none of A–D.

``check`` evaluates with b = 1.1; p is the power of a."""
from math import log

PARAMS = {'p': 65}
ANSWER = 26
VARIANTS = [{'p': 50}]


def solve(p=65):
    return p * 10 / 25


def check(p=65):
    b = 1.1
    a = b ** 10
    return round(log(a ** p) / log(b ** 25), 9)
