"""ข้อ 21 — a = 3, c = 5, b = 4: 12/k = 9 and 12/ℓ = 16, so 3k + 4ℓ = 4 + 3 = 7.

``check`` puts two points of the curve, found from |PF₁ − PF₂| = 2a, into the equation."""
from fractions import Fraction

PARAMS = {'c': 5, 'axis': 6, 'n': 12}
ANSWER = 7
VARIANTS = [{'c': 13, 'axis': 10, 'n': 3600}, {'n': 144}]


def solve(c=5, axis=6, n=12):
    a2 = Fraction(axis, 2) ** 2
    return 3 * n / a2 + 4 * n / (c * c - a2)


def check(c=5, axis=6, n=12):
    a = axis / 2
    k = n / (a * a)                     # (a, 0) is on the curve
    lo, hi = 0.0, 1000.0                # the point (c, y) above a focus
    for _ in range(100):
        y = (lo + hi) / 2
        lo, hi = (y, hi) if (4 * c * c + y * y) ** 0.5 - y > axis else (lo, y)
    return 3 * k + 4 * (k * c * c - n) / (lo * lo)
