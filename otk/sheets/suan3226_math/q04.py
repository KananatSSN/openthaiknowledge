"""ข้อ 4 — the divisor divides 72, 108 and 126: the largest is 18.

The answer is the divisor. ``check`` tries divisors from the top."""

PARAMS = {'n': (75, 111, 129), 'r': 3}
ANSWER = 18
VARIANTS = [{'n': (75, 111, 135)}, {'r': 1, 'n': (73, 109, 127)}, {'n': (40, 64, 100), 'r': 4}]


def solve(n=(75, 111, 129), r=3):
    import math
    return math.gcd(*(x - r for x in n))


def check(n=(75, 111, 129), r=3):
    return next(d for d in range(min(n), r, -1) if all(x % d == r for x in n))
