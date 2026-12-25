"""ข้อ 21 — |u + 2v|² = 9 gives 8 + 4u·v = 9 and u·v = ¼, so |u × v|² = 4 − 1/16 = 63/16.

``sizes`` holds the lengths and ``n`` the numbers 1, 2, 3. ``check`` turns v until the third length fits."""
import math
from fractions import Fraction

PARAMS = {'sizes': (2, 1, 1), 'n': (1, 2, 3)}
ANSWER = Fraction(63, 16)
VARIANTS = [{'sizes': (1, 1, 1), 'n': (2, 3, 4)}, {'sizes': (3, 2, 1), 'n': (1, 1, 4)}, {'sizes': (2, 2, 3), 'n': (1, 1, 1)}]


def solve(sizes, n):
    (u, v, w), (p, q, r) = sizes, n
    dot = Fraction((r * w) ** 2 - (p * u) ** 2 - (q * v) ** 2, 2 * p * q)
    return u * u * v * v - dot * dot


def check(sizes, n):
    (u, v, w), (p, q, r) = sizes, n
    third = lambda t: math.hypot(p * u + q * v * math.cos(t), q * v * math.sin(t)) / r
    lo, hi = 0.0, math.pi
    for _ in range(100):
        t = (lo + hi) / 2
        lo, hi = (t, hi) if third(t) > w else (lo, t)
    return (u * v * math.sin(lo)) ** 2
