"""ข้อ 9 — u + v = (−2, 3, 6) and u − v = (−4, 5, 20): lengths 7 and 21; the volume |16 − 8x| = 8 gives x = 1, 3.

``check`` uses the sides and the angle, and tests x in quarters; V is the volume."""
from fractions import Fraction
from math import sqrt

PARAMS = {'V': 8}
ANSWER = '(1) 7 และ 21; (2) x = 1, 3'
VARIANTS = [{'V': 16}]
U, W = (-3, 4, 13), (1, -1, -7)


def solve(V=8):
    lengths = sorted(sqrt(sum((a + s * b) ** 2 for a, b in zip(U, W))) for s in (1, -1))
    # u × v = (−15, −8, −1), so the triple product is 15 − 8x + 1
    xs = sorted(Fraction(16 - s * V, 8) for s in (1, -1))
    return f'(1) {lengths[0]:g} และ {lengths[1]:g}; (2) x = {xs[0]}, {xs[1]}'


def check(V=8):
    uu, ww, uw = sum(a * a for a in U), sum(a * a for a in W), sum(a * b for a, b in zip(U, W))
    lengths = sorted((sqrt(uu + ww + 2 * uw), sqrt(uu + ww - 2 * uw)))

    def volume(x):
        (a, b, c), (d, e, f), (g, h, i) = U, W, (-1, x, -1)
        return abs(a * (e * i - f * h) - b * (d * i - f * g) + c * (d * h - e * g))
    xs = [Fraction(k, 4) for k in range(-200, 201) if volume(Fraction(k, 4)) == V]
    return f'(1) {lengths[0]:g} และ {lengths[1]:g}; (2) x = {", ".join(map(str, xs))}'
