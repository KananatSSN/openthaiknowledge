"""ข้อ 4 — m has 2⁵ and 5², and 1000 = 2³ · 5³: the greatest common divisor is 2³ · 5² = 200.

``check`` tries the divisors; e is the 3."""
from math import gcd

PARAMS = {'e': 3}
ANSWER = 200
VARIANTS = [{'e': 2}]


def solve(e=3):
    return gcd(5 * 6 * 7 * 8 * 9 * 10, 10 ** e)


def check(e=3):
    m = 151200
    return max(d for d in range(1, 10 ** e + 1) if m % d == 0 and 10 ** e % d == 0)

