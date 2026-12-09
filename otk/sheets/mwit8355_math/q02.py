"""ข้อ 2 — y = √576 = 24, ∛x = gcd(24, 18) = 6 so x = 216, and lcm(216, 720) = 2160.

The answer is the lcm. ``check`` searches x and the lcm by brute force.
"""

from math import gcd, isqrt, lcm

PARAMS = {"sq": 576, "g": 18, "L": 720}
ANSWER = 2160
VARIANTS = [{"sq": 900}, {"g": 12}, {"L": 1000}]


def solve(sq=576, g=18, L=720):
    y = isqrt(sq)
    x = gcd(y, g) ** 3
    return lcm(x, L)


def check(sq=576, g=18, L=720):
    y = next(v for v in range(1, sq + 1) if v * v == sq)
    d = max(k for k in range(1, g + 1) if g % k == 0 and y % k == 0)
    x = next(v for v in range(1, d ** 3 + 1) if round(v ** (1 / 3)) ** 3 == v and round(v ** (1 / 3)) == d)
    m = max(x, L)
    while m % x or m % L:
        m += max(x, L)
    return m
