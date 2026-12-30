"""ข้อ 20 — The sum is 8, so A = 3, B = 6, C = −1, D = 0 and the greatest common divisor is 1.

``check`` tries whole numbers; right holds the right sides."""
from math import gcd

PARAMS = {'right': (11, 14, 7, 8)}
ANSWER = 1
VARIANTS = [{'right': (12, 15, 15, 18)}]


def solve(right=(11, 14, 7, 8)):
    total = sum(right) // 5
    return gcd(*(r - total for r in right))


def check(right=(11, 14, 7, 8)):
    r = range(-12, 13)
    for a in r:
        for b in r:
            for c in r:
                d = right[0] - 2 * a - b - c
                if a + 2 * b + c + d == right[1] and a + b + 2 * c + d == right[2] and a + b + c + 2 * d == right[3]:
                    return max(k for k in range(1, 40) if all(v % k == 0 for v in (a, b, c, d)))

