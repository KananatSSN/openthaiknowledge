"""ข้อ 18 — The sides are 15, 2 + r and 13 + r, so the area is √(26r(15 + r)) = 156, r(15 + r) = 936 and r = 24.

``check`` tries whole radii with Heron's formula; area is the 156, p and q are the known radii."""
from math import isqrt, sqrt

PARAMS = {'area': 156, 'p': 2, 'q': 13}
ANSWER = 24
VARIANTS = [{'area': 6, 'p': 1, 'q': 2}]


def solve(area=156, p=2, q=13):
    return (isqrt((p + q) ** 2 + 4 * area * area // (p * q)) - p - q) // 2


def check(area=156, p=2, q=13):
    for r in range(1, 1000):
        a, b, c = p + q, p + r, q + r
        s = (a + b + c) / 2
        if abs(sqrt(s * (s - a) * (s - b) * (s - c)) - area) < 1e-9:
            return r

