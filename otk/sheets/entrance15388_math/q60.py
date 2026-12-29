"""ข้อ 60 — a² = b² + c² − bc gives A = 60°, then sin B = √2/2 gives B = 45°: 1 + 2 sin² 90°.

``check`` builds the triangle with b = 2 and measures the angles."""
from math import acos, pi, sin

PARAMS = {'p': 3, 'q': 2}                       # sin²(pA − qB)
ANSWER = 3
VARIANTS = [{'p': 2}, {'q': 1}]


def solve(p=3, q=2):
    return 1 + 2 * sin((60 * p - 45 * q) * pi / 180) ** 2


def check(p=3, q=2):
    b, a, lo, hi = 2, 6 ** 0.5, 1.0, 50.0
    for _ in range(200):
        c = (lo + hi) / 2
        lo, hi = (c, hi) if (a + b + c) * (a - b - c) > -3 * b * c else (lo, c)
    c = lo
    A, B = acos((b * b + c * c - a * a) / (2 * b * c)), acos((a * a + c * c - b * b) / (2 * a * c))
    return 1 + 2 * sin(p * A - q * B) ** 2
