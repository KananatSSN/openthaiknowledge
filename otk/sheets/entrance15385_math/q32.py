"""ข้อ 32 — ab = 165 with 5 | a, 3 | b and a < b: a = 5, b = 33.

``check`` tries every pair."""
from math import gcd, lcm

PARAMS = {'m': 165}
ANSWER = 3
VARIANTS = [{'m': 105}, {'m': 285}]


def solve(m=165):
    return m // 5 % 5                           # with one more prime p the only choice is a = 5, b = 3p


def check(m=165):
    out, = {b % a for a in range(5, m + 1, 5) for b in range(3, m + 1, 3) if a < b and gcd(a, b) == 1 and lcm(a, b) == m}
    return out
