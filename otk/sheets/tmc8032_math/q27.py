"""ข้อ 27 — f(x) = x + 543 is the only choice, g(x) = x + c, and (c² − 543²)/2 is first whole for c = 545: 1088.

``check`` searches the coefficients and computes the area between the two triangles; v is f(2025)."""
from fractions import Fraction

PARAMS = {'v': 2568}
ANSWER = 1088
VARIANTS = [{'v': 2525}]


def solve(v=2568):
    b = v - 2025
    return ((b + 2) ** 2 - b * b) // 2


def check(v=2568):
    best = None
    for a in range(1, v // 2025 + 1):
        b = v - 2025 * a
        if b < 1:
            continue
        for c in range(b + 1, b + 50):                 # parallel lines, g above f
            area = Fraction(c, a) * c / 2 - Fraction(b, a) * b / 2
            if area.denominator == 1:
                best = area if best is None else min(best, area)
                break
    return int(best)
