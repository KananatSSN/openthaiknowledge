"""ข้อ 28 — f = (x² − 4x − 1)(x² − 10x + 30), so 1 − a + b − c + d = f(−1) = 4 · 41 = 164 and the value is 163.

``check`` multiplies out the four roots; r is the real part 5."""
from math import sqrt

PARAMS = {'r': 5}
ANSWER = 163
VARIANTS = [{'r': 3}]


def solve(r=5):
    return (1 + 4 - 1) * (1 + 2 * r + r * r + 5) - 1


def check(r=5):
    poly = [1]
    for t in (2 + sqrt(5), 2 - sqrt(5), complex(r, sqrt(5)), complex(r, -sqrt(5))):
        poly = [u - t * v for u, v in zip(poly + [0], [0] + poly)]
    _, a, b, c, d = poly
    return round((d - c + b - a).real, 6)
