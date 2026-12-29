"""ข้อ 38 — f = |cos x| + cos x is 0 where cos x ≤ 0, from π/2 to 3π/2.

``check`` tests each interval degree by degree."""
from math import cos, pi, sqrt

PARAMS = {'sign': 1}                            # √(cos² x) + sign · cos x
ANSWER = '3'
VARIANTS = [{'sign': -1}]


def solve(sign=1):
    return '3' if sign > 0 else '4'


def check(sign=1):
    def f(d):
        c = cos(d * pi / 180)
        return sqrt(c * c) + sign * c

    def same(a, b, g):
        return all(abs(f(d) - g(cos(d * pi / 180))) < 1e-9 for d in range(a, b + 1))
    truth = (same(0, 180, lambda c: 2 * c), same(180, 360, lambda c: 2 * c), same(90, 270, lambda c: 0), same(270, 360, lambda c: 0))
    return ', '.join(str(i) for i, t in enumerate(truth, 1) if t)
