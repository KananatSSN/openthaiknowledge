"""ข้อ 27 — f = (x² − 4x − 1)(x² − 10x + 20), so f(−1) = 4 · 31 = 124 and the value is 124 − 1 = 123.

``check`` multiplies out the four roots; r is the whole part 5."""
from math import sqrt

PARAMS = {'r': 5}
ANSWER = 123
VARIANTS = [{'r': 3}]


def solve(r=5):
    return (1 + 4 - 1) * (1 + 2 * r + r * r - 5) - 1


def check(r=5):
    poly = [1]
    for t in (2 + sqrt(5), 2 - sqrt(5), r + sqrt(5), r - sqrt(5)):
        poly = [u - t * v for u, v in zip(poly + [0], [0] + poly)]
    _, a, b, c, d = poly
    return round(-a + b - c + d, 6)
