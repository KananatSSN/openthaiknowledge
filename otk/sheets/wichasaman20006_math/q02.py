"""ข้อ 2 — n divides 166 − 1 = 165 and 1101 − 1 = 1100, so the largest is gcd(165, 1100) = 55 (and 55 > 1, the
remainder).

``check`` tries n downward from the smaller number."""
import math

PARAMS = {'a': 166, 'b': 1101, 'r': 1}
ANSWER = 55
VARIANTS = [{'a': 100, 'b': 136, 'r': 4}, {'a': 50, 'b': 77, 'r': 5}, {'a': 61, 'b': 97}]


def solve(a=166, b=1101, r=1):
    g = math.gcd(a - r, b - r)
    return g if g > r else None


def check(a=166, b=1101, r=1):
    for n in range(min(a, b), 0, -1):
        if a % n == r and b % n == r:
            return n
    return None
