"""ข้อ 4 — 135, 55 and 45.

``check`` tries the first number; s is the sum."""
from math import gcd

PARAMS = {'s': 235}
ANSWER = 5
VARIANTS = [{'s': 250}]


def solve(s=235):
    a = (s + 80 + 90) // 3
    return gcd(a, a - 80, a - 90)


def check(s=235):
    for a in range(91, s):
        if a + (a - 80) + (a - 90) == s:
            return max(d for d in range(1, a) if a % d == (a - 80) % d == (a - 90) % d == 0)

