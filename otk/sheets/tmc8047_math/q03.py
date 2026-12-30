"""ข้อ 3 — (x + y)² + (x − y)² = 2(x² + y²) = 2 · 4569 = 9138.

``check`` uses the roots as numbers; p and q are the numbers under the roots."""
from math import sqrt

PARAMS = {'p': 2556, 'q': 2013}
ANSWER = 9138
VARIANTS = [{'p': 2555, 'q': 2012}]


def solve(p=2556, q=2013):
    return 2 * (p + q)


def check(p=2556, q=2013):
    x, y = sqrt(p), sqrt(q)
    return round((x + y) ** 2 + (x - y) ** 2, 6)

