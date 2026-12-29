"""ข้อ 20 — u · v = 6, so |u||v| = 12 and |u|² + |v|² = 25: the sum is √49.

``check`` tries whole lengths."""
from math import sqrt

PARAMS = {'s': 37, 'd': 13}
ANSWER = 7
VARIANTS = [{'s': 7, 'd': 3}, {'s': 19, 'd': 7}]


def solve(s=37, d=13):
    return sqrt((s + d) / 2 + 2 * (s - d) / 2)


def check(s=37, d=13):
    out, = {a + b for a in range(1, 40) for b in range(1, 40) if a * a + b * b + a * b == s and a * a + b * b - a * b == d}
    return out
