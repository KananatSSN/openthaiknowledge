"""ข้อ 137 — 3A − 2A⁻¹ = 5I gives B = (3/2)A and det B = (27/8) · 80 = 270.

``check`` shows B = (3/2)A for both possible eigenvalues and scales a matrix with the given determinant; no matrix meets
both conditions of the problem, d is the stated det A."""
from fractions import Fraction

PARAMS = {'d': 80}
ANSWER = 270
VARIANTS = [{'d': 8}]


def solve(d=80):
    return 27 * d / 8


def check(d=80):
    values = [Fraction(n, 3) for n in range(-30, 31) if n and 3 * Fraction(n, 3) ** 2 - 2 == 5 * Fraction(n, 3)]
    ratios = {(1 / t + Fraction(5, 2)) / t for t in values}
    assert len(values) == 2 and len(ratios) == 1
    k = ratios.pop()
    (a, b, c), (p, q, r), (x, y, z) = [[k * v for v in row] for row in ((1, 2, 3), (0, 1, 4), (0, 0, d))]
    return float(a * (q * z - r * y) - b * (p * z - r * x) + c * (p * y - q * x))
