"""ข้อ 22 — a = 4; each 1/(√(n + 1) − √n) is √(n + 1) + √n, so the sum collapses to √8 − √2 = √2, and 4² = 16.

``check`` tries a and adds the fractions."""
from math import sqrt

PARAMS = {'c': 3, 'top': 8}
ANSWER = 16
VARIANTS = [{'c': 5}, {'c': 5, 'top': 18}]


def solve(c=3, top=8):
    # squaring: x − c = x − 2√x + 1; the sum telescopes to √top − √2
    a = ((c + 1) / 2) ** 2
    return round(a ** ((sqrt(top) - sqrt(2)) ** 2), 6)


def check(c=3, top=8):
    a = next(k / 4 for k in range(4 * c, 400) if abs(sqrt(k / 4 - c) - sqrt(k / 4) + 1) < 1e-12)
    b = sum((-1) ** (top - n) / (sqrt(n) - sqrt(n - 1)) for n in range(top, 2, -1))
    return round(a ** (b * b), 6)
