"""ข้อ 7 — 2πr = 4s gives s = πr/2 and b = π²r²/4, so a = πr² = 4b/π. The answer is the option number.

``check`` tests a circle; k is the number of equal sides (4)."""
from math import pi

PARAMS = {'k': 4}
ANSWER = 3
VARIANTS = [{'k': 6}]


def solve(k=4):
    # a = πr² with r = ks/(2π): a = k²s²/(4π)
    return 3 if k * k / 4 == 4 else None


def check(k=4):
    r = 1.7
    a, b = pi * r * r, (2 * pi * r / k) ** 2
    return next((i for i, v in enumerate((b, 4 * pi * b, 4 * b / pi, b / pi), 1) if abs(a - v) < 1e-9), None)

