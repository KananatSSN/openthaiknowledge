"""ข้อ 5 — (2ⁿ)² must pass 20: 16 is too little, 64 is enough, so n = 3.

``check`` tries n = 1, 2, …"""
from math import floor, log2

PARAMS = {'c': 20}
ANSWER = 3
VARIANTS = [{'c': 5}, {'c': 100}]


def solve(c=20):
    return floor(log2(c) / 2) + 1


def check(c=20):
    def g(x):
        return 1 if x <= 1 else x * x - c
    return next(n for n in range(1, 50) if g(2 ** n) > 0)
