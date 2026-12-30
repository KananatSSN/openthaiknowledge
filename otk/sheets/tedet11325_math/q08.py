"""ข้อ 8 — 72 has the common divisor 36. The answer is the option number.

``check`` lists the common divisors; o lists the options."""
from math import gcd

PARAMS = {'o': (24, 48, 60, 72, 84)}
ANSWER = 4
VARIANTS = [{'o': (24, 72, 60, 48, 84)}]


def solve(o=(24, 48, 60, 72, 84)):
    return next(k for k, a in enumerate(o, 1) if 12 % gcd(36, a))


def check(o=(24, 48, 60, 72, 84)):
    bad = [k for k, a in enumerate(o, 1) if max(d for d in range(1, 37) if 36 % d == a % d == 0) not in (1, 2, 3, 4, 6, 12)]
    return bad[0] if len(bad) == 1 else None

