"""ข้อ 18 — The surface stays 52k² = 208, so k = 2 and 192 − 40 is left.

``check`` tries the scale; s is the surface 208."""
from math import isqrt

PARAMS = {'s': 208}
ANSWER = 152
VARIANTS = [{'s': 468}]


def solve(s=208):
    k = isqrt(s // 52)
    return 24 * k ** 3 - 40


def check(s=208):
    for k in range(1, 50):
        a, b, c = 4 * k, 2 * k, 3 * k
        if a * b + a * b + 2 * a * c + 2 * b * c == s:
            return a * b * c - 4 * 10
    return None

