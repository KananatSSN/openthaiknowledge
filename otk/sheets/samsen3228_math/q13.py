"""ข้อ 13 — the big circle (616) less the small circle on OD (154) less triangle ABC (½·28·14 = 196): 266.

The answer is the shaded area with π = 22/7. ``check`` confirms on a grid that the small circle and the triangle do not overlap, then
adds the pieces."""

from fractions import Fraction

PARAMS = {'r': 14}
ANSWER = 266
VARIANTS = [{'r': 7}, {'r': 21}, {'r': 28}]


def solve(r=14):
    R = Fraction(r)
    v = Fraction(22, 7) * R * R - Fraction(22, 7) * (R / 2) ** 2 - R * R
    return int(v) if v.denominator == 1 else float(v)


def check(r=14):
    small = lambda x, y: (x + r / 2) ** 2 + y ** 2 < (r / 2) ** 2 - 1e-9
    tri = lambda x, y: x > 1e-9 and abs(y) < r - x - 1e-9
    n = 200
    for i in range(n + 1):
        for j in range(n + 1):
            x, y = -r + 2 * r * i / n, -r + 2 * r * j / n
            assert not (small(x, y) and tri(x, y))
    v = 22 / 7 * r * r - 22 / 7 * (r / 2) ** 2 - r * r
    return int(round(v)) if abs(v - round(v)) < 1e-9 else v
