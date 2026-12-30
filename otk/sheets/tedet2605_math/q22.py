"""ข้อ 22 — a = 3 and b = 2 − √3 ≈ 0.27: 9.07.

``check`` computes with integers scaled up; n is the 5."""
from math import floor, isqrt, sqrt

PARAMS = {'n': 5}
ANSWER = 9
VARIANTS = [{'n': 6}]


def solve(n=5):
    x = n - sqrt(3)
    a = floor(x)
    return floor(a * a + (x - a) ** 2)


def check(n=5):
    big = 10 ** 9
    x = n * big - isqrt(3 * big * big)
    a, b = divmod(x, big)
    return (a * a * big * big + b * b) // (big * big)

