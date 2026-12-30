"""ข้อ 23 — 407 = 37 · 11 and 11 = 1 + 2 + 8.

``check`` goes through all triples; s is the sum."""
from math import gcd

PARAMS = {'s': 407}
ANSWER = 296
VARIANTS = [{'s': 91}]


def solve(s=407):
    d = max(d for d in range(1, s + 1) if s % d == 0 and s // d >= 6)
    return (s // d - 3) * d


def check(s=407):
    best = max((gcd(a, b, s), s - a - b) for a in range(1, s // 3) for b in range(a + 1, (s - a + 1) // 2))
    return best[1]

