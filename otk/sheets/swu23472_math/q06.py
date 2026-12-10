"""ข้อ 6 — ห.ร.ม.(713, 2231) = 23, and ค.ร.น.(20, 30) = 60.

The answer is the ค.ร.น. ``check`` tries candidates."""

PARAMS = {'a': 713, 'b': 2231, 'm': 3, 'p': 7}
ANSWER = 60
VARIANTS = [{'p': 9}, {'m': 5}, {'a': 713, 'b': 1891}]


def solve(a=713, b=2231, m=3, p=7):
    import math
    n = math.gcd(a, b)
    return math.lcm(n - m, n + p)


def check(a=713, b=2231, m=3, p=7):
    n = max(d for d in range(1, min(a, b) + 1) if a % d == 0 and b % d == 0)
    return next(k for k in range(1, 10 ** 6) if k % (n - m) == 0 and k % (n + p) == 0)
