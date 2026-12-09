"""ข้อ 18 — the largest number dividing 278 and 465 with remainders 2 and 5 divides 276 and 460: gcd = 92.

The answer is the divisor. ``check`` searches downward."""

PARAMS = {'a': (278, 2), 'b': (465, 5)}
ANSWER = 92
VARIANTS = [{'a': (100, 4)}, {'b': (300, 0)}, {'a': (50, 2), 'b': (77, 5)}]


def solve(a=(278, 2), b=(465, 5)):
    from math import gcd
    g = gcd(a[0] - a[1], b[0] - b[1])
    return g if g > max(a[1], b[1]) else None


def check(a=(278, 2), b=(465, 5)):
    return next((d for d in range(min(a[0], b[0]), 0, -1) if a[0] % d == a[1] and b[0] % d == b[1]), None)
