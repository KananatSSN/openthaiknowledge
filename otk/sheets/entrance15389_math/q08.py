"""ข้อ 8 — x = 9a and y = 9b with ab = 3135 = 3 · 5 · 11 · 19; a = 55 and b = 57.

``check`` tries every divisor of the l.c.m."""
from math import gcd

PARAMS = {'lcm': 28215}
ANSWER = 18
VARIANTS = [{'lcm': 12285}, {'lcm': 16065}]


def _primes(n):
    return sum(n % p == 0 and all(p % q for q in range(2, p)) for p in range(2, 100))


def solve(lcm=28215):
    m = lcm // 9
    a, = [a for a in range(1, m) if m % a == 0 and a * a < m and gcd(a, m // a) == 1 and _primes(9 * a) == 3]
    return 9 * (m // a - a)


def check(lcm=28215):
    d = [x for x in range(9, lcm + 1, 9) if lcm % x == 0]
    out = {y - x for x in d for y in d if x < y and gcd(x, y) == 9 and x * y == 9 * lcm and _primes(x) == 3}
    v, = out
    return v
