"""ข้อ 21 — A = −1006 and B = 1006 · 2013, so 1006 divides all four numbers and is A itself.

``check`` adds the numbers and tries the divisors; n is the 2012."""
from math import gcd

PARAMS = {'n': 2012}
ANSWER = 1006
VARIANTS = [{'n': 100}]


def solve(n=2012):
    return gcd(n // 2, n // 2 * (n + 1))


def check(n=2012):
    a = sum(k if k % 2 else -k for k in range(1, n + 1))
    b = sum(range(1, n + 1))
    return max(d for d in range(1, abs(a) + 1) if a % d == b % d == (a - b) % d == (a + b) % d == 0)

