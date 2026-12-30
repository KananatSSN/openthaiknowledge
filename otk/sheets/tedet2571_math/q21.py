"""ข้อ 21 — 112 = 7 · 4², so n = 7k² with k below 4.

``check`` tests every n; v is the 112."""
from fractions import Fraction
from math import isqrt

PARAMS = {'v': 112}
ANSWER = 98
VARIANTS = [{'v': 180}]


def solve(v=112):
    free, root = v, 1
    for k in range(2, v):
        while free % (k * k) == 0:
            free //= k * k
            root *= k
    return sum(free * k * k for k in range(1, root))


def check(v=112):
    def square(n):
        return isqrt(n) ** 2 == n
    total = 0
    for n in range(1, v):
        x = Fraction(v, n)
        if square(x.numerator) and square(x.denominator):
            total += n
    return total

