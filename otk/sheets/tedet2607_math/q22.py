"""ข้อ 22 — (n − 6)(n − 18) is prime for n = 19 and n = 5: both give 13.

``check`` tests a wide range; m is the 24."""
from math import isqrt

PARAMS = {'m': 24, 'c': 108}
ANSWER = 24
VARIANTS = [{'m': 26, 'c': 133}]


def solve(m=24, c=108):
    d = isqrt(m * m // 4 - c)            # the roots are m/2 - d and m/2 + d; one factor must be 1 or -1
    n = m // 2 + d + 1
    return n + (m - n) if all((2 * d + 1) % k for k in range(2, 2 * d + 1)) else 0


def check(m=24, c=108):
    def prime(v):
        return v > 1 and all(v % k for k in range(2, int(v ** 0.5) + 1))
    return sum(n for n in range(-300, 300) if prime(n * n - m * n + c))

