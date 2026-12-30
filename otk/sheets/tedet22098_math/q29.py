"""ข้อ 29 — ab = 140 with a and b coprime.

``check`` tries A; m is the least common multiple."""
from math import gcd

PARAMS = {'m': 2520}
ANSWER = 4
VARIANTS = [{'m': 360}]


def solve(m=2520):
    k = m // 18
    return sum(k % a == 0 and gcd(a, k // a) == 1 and a * a < k for a in range(1, k + 1))


def check(m=2520):
    return sum(m % a == 0 and 18 * m % a == 0 and a < 18 * m // a and gcd(a, 18 * m // a) == 18 for a in range(18, m + 1, 18))

