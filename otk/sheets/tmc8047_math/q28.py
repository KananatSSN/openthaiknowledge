"""ข้อ 28 — AB can be 1 to 7 and so can AC; (1, 7), (5, 5) and (7, 1) are counted twice: 7 + 7 − 3 = 11.

``check`` lists the triangles by AB²; h is BC² = 50."""
from math import isqrt

PARAMS = {'h': 50}
ANSWER = 11
VARIANTS = [{'h': 25}]


def solve(h=50):
    legs = range(1, isqrt(h - 1) + 1)
    return 2 * len(legs) - sum(isqrt(h - a * a) ** 2 == h - a * a for a in legs)


def check(h=50):
    # AB² must be a whole number, because AB² or 50 − AB² is a square
    squares = {k * k for k in range(1, h)}
    return sum(s in squares or h - s in squares for s in range(1, h))

