"""ข้อ 13 — with t = |x − 5|, t² − t < 30 means t < 6: x − 5 = −5, …, 5, eleven integers.

The answer is how many integers satisfy (x − h)² − |x − h| < c. ``check`` tests every integer."""

import math

PARAMS = {'h': 5, 'c': 30}
ANSWER = 11
VARIANTS = [{'c': 31}, {'h': -2, 'c': 12}, {'c': 2}]


def solve(h=5, c=30):
    tmax = (1 + math.sqrt(1 + 4 * c)) / 2             # t² − t − c < 0 for 0 ≤ t < tmax
    t = math.ceil(tmax) - 1
    return 2 * t + 1


def check(h=5, c=30):
    return sum(1 for x in range(-1000, 1001) if (x - h) ** 2 - abs(x - h) < c)
