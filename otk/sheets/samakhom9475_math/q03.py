"""ข้อ 3 — The corners are (−2, 1), (2, −3) and (5, 4): area |4 · 3 + 4 · 7|/2 = 20.

``check`` cuts the triangle into strips; c is the constant 23."""
from fractions import Fraction

PARAMS = {'c': 23}
ANSWER = 20
VARIANTS = [{'c': 33}]
TOL = 1e-6


def solve(c=23):
    # determinant formula: D²/(2|C₁C₂C₃|)
    rows = ((1, 1, 1), (3, -7, 13), (7, -3, -c))
    (a, b, p), (d, e, q), (g, h, r) = rows
    det = a * (e * r - q * h) - b * (d * r - q * g) + p * (d * h - e * g)
    return float(Fraction(det * det, 2 * abs((d * h - e * g) * (a * h - b * g) * (a * e - b * d))))


def check(c=23):
    # y ≥ −1 − x, y ≤ (3x + 13)/7, y ≥ (7x − c)/3
    n, lo, hi = 200000, -10.0, 30.0
    w = (hi - lo) / n
    total = 0.0
    for k in range(n):
        x = lo + (k + 0.5) * w
        total += max(0.0, (3 * x + 13) / 7 - max(-1 - x, (7 * x - c) / 3))
    return total * w
