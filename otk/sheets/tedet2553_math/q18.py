"""ข้อ 18 — The number divides 52, 78 and 104.

``check`` tries every number of students; c is the 102 eggs."""
from math import gcd

PARAMS = {'c': 102}
ANSWER = 26
VARIANTS = [{'c': 89}]


def solve(c=102):
    return gcd(52, 78, c + 2)


def check(c=102):
    return max(n for n in range(5, 56) if 55 % n == 3 and 82 % n == 4 and (c + 2) % n == 0)

