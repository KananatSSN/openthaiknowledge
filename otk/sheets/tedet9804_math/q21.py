"""ข้อ 21 — 3/4 · (1 + 1 + 4 + 9 + 25 + 64).

``check`` uses the product of two sides of the whole rectangle; n is the number of squares 6."""
from fractions import Fraction

PARAMS = {'n': 6}
ANSWER = 78
VARIANTS = [{'n': 5}]


def solve(n=6):
    a, b, total = 1, 1, 0
    for _ in range(n):
        total += a * a
        a, b = b, a + b
    return Fraction(3 * total, 4)


def check(n=6):
    w, h = 1, 1                                  # the rectangle made by the squares so far
    for _ in range(n - 1):
        w, h = max(w, h), w + h if w == h else max(w, h) + min(w, h)
        w, h = sorted((w, h))
    return Fraction(3, 4) * w * h

