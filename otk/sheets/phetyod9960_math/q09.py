"""ข้อ 9 — 2^(−4x) = 2⁶ · 2² gives x = −2, and −8 + 8 = 0.

``check`` bisects the equation."""
from math import cos, pi, sin

PARAMS = {'e': 30}
ANSWER = 0
VARIANTS = [{'e': 20}]


def solve(e=30):
    x = -(e / 5 + 2) / 4
    return x ** 3 - 4 * x


def check(e=30):
    right = (2 ** e) ** (1 / 5) / cos(pi / 3) ** 2
    lo, hi = -10.0, 10.0
    for _ in range(100):
        x = (lo + hi) / 2
        lo, hi = (x, hi) if sin(pi / 6) ** (4 * x) > right else (lo, x)
    return lo ** 3 - 4 * lo
