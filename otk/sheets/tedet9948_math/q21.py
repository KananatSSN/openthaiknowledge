"""ข้อ 21 — The height on AC = 2.5 km is 1.2 km.

``check`` walks along AC to the nearest point; a is the 2,000 m."""
from fractions import Fraction
from math import hypot, isqrt

PARAMS = {'a': 2000}
ANSWER = 300
VARIANTS = [{'a': 1125}]


def solve(a=2000):
    return 1500 - Fraction(a * 1500, isqrt(a * a + 1500 ** 2))


def check(a=2000):
    low, high = 0.0, 1.0
    far = lambda t: hypot(1500 * t, a * (1 - t))
    for _ in range(200):
        p, q = low + (high - low) / 3, high - (high - low) / 3
        low, high = (low, q) if far(p) < far(q) else (p, high)
    return round(1500 - far(low), 6)

