"""ข้อ 1.6 — the rectangle (42 × 14 = 588) less triangle AED (½·14·28 = 196) less the upper half circle (½·(22/7)·49 = 77) leaves 315.

The answer is the shaded area with π = 22/7. ``check`` measures the triangle with the shoelace formula and the half circle as a sum of
thin strips scaled to π = 22/7."""

from fractions import Fraction

PARAMS = {'w': 42, 'h': 14}
ANSWER = 315
VARIANTS = [{'w': 56}, {'w': 35}, {'w': 70, 'h': 28}]


def solve(w=42, h=14):
    r = Fraction(h, 2)
    v = w * h - Fraction(h * (w - h), 2) - Fraction(22, 7) * r * r / 2
    return int(v) if v.denominator == 1 else float(v)


def check(w=42, h=14):
    import math
    r = h / 2
    A, D, E = (0.0, h), (0.0, 0.0), (w - h, r)
    tri = abs(A[0] * (D[1] - E[1]) + D[0] * (E[1] - A[1]) + E[0] * (A[1] - D[1])) / 2
    n = 200000
    half = sum(math.sqrt(max(0.0, r * r - (-r + (i + 0.5) * 2 * r / n) ** 2)) for i in range(n)) * 2 * r / n
    half *= (22 / 7) / math.pi
    v = w * h - tri - half
    return int(round(v)) if abs(v - round(v)) < 1e-3 else v
