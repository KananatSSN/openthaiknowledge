"""ข้อ 23 — ab = 8 and a² + b² = 32: 16.

``check`` solves for a and b; m is the 24."""
from math import sqrt

PARAMS = {'m': 24}
ANSWER = 16
VARIANTS = [{'m': 20}]


def solve(m=24):
    return m - (40 - m) // 2


def check(m=24):
    ab, squares = (40 - m) / 2, (40 + m) / 2
    s, d = sqrt(squares + 2 * ab), sqrt(squares - 2 * ab)
    a, b = (s + d) / 2, (s - d) / 2
    return round((a - b) ** 2, 9) if abs(a * a + a * b + b * b - 40) < 1e-9 else None

