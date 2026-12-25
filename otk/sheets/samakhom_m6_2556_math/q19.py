"""ข้อ 19 — y = kx gives kx² = 648,000 = 2⁶·3⁴·5³, so x is any divisor of 2³·3²·5: 4·3·2 = 24.

``n`` is the 648,000. ``solve`` counts exponents; ``check`` tries every x."""
import math

PARAMS = {'n': 648000}
ANSWER = 24
VARIANTS = [{'n': 72}, {'n': 1000}, {'n': 5040}]


def solve(n):
    ways, p = 1, 2
    while n > 1:
        e = 0
        while n % p == 0:
            n //= p
            e += 1
        ways *= e // 2 + 1
        p += 1
    return ways


def check(n):
    return sum(n % x == 0 and n // x % x == 0 for x in range(1, math.isqrt(n) + 1))
