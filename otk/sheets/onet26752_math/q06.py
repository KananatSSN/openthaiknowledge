"""ข้อ 6 — a divides 165 and 90, so a = 15, and 20 is not a multiple of 3.

``check`` tries the divisors; n is the 170."""
from math import gcd

PARAMS = {'n': 170}
ANSWER = 3
VARIANTS = [{'n': 185}]


def solve(n=170):
    a = gcd(n - 5, 90)
    return next(k for k in (2, 3, 4, 5) if (a + 5) % k)


def check(n=170):
    a = max(d for d in range(6, n) if n % d == 5 and 94 % d == 4)
    out = [k for k in (2, 3, 4, 5) if (a + 5) // k * k != a + 5]
    return out[0]

