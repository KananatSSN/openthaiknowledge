"""ข้อ 33 — x = 24·720/120 = 144, so x + 1 = 145.

``check`` tries every x."""
import math

PARAMS = {'n': 120, 'g': 24, 'm': 720}
ANSWER = 145
VARIANTS = [{'n': 60, 'g': 12, 'm': 180}, {'g': 40, 'm': 240}, {'n': 45, 'g': 9, 'm': 90}]


def solve(n=120, g=24, m=720):
    return g * m // n + 1


def check(n=120, g=24, m=720):
    return next(x + 1 for x in range(1, m + 1) if math.gcd(n, x) == g and math.lcm(n, x) == m)
