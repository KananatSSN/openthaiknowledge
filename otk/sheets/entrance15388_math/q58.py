"""ข้อ 58 — 15015 = 3 · 5 · 7 · 11 · 13; x is 7 · 13 or 11 · 13, and y = 165 or 105.

``check`` tries every x and every divisor y."""
from math import gcd

PARAMS = {'lo': 80, 'hi': 200}
ANSWER = 270
VARIANTS = [{'hi': 100}, {'lo': 60}]


def solve(lo=80, hi=200):
    p = (3, 5, 7, 11, 13)
    return sum(15015 // (a * b) for a in p for b in p if a < b and lo < a * b < hi)


def check(lo=80, hi=200):
    def two_primes(x):
        d = [k for k in range(2, x) if x % k == 0]
        return len(d) == 2 and d[0] * d[1] == x
    ys = [y for y in range(1, 15016) if 15015 % y == 0]
    return sum({y for x in range(lo + 1, hi) if two_primes(x) for y in ys if gcd(x, y) == 1 and x * y == 15015})
