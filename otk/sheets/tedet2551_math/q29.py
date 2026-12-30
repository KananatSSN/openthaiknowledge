"""ข้อ 29 — FD is a quarter of BC, and G lies a fifth of the height below AD: 1/40 of the rectangle.

``check`` computes with coordinates; s is the 3 cm²."""
from fractions import Fraction

PARAMS = {'s': 3}
ANSWER = 120
VARIANTS = [{'s': 2}]


def solve(s=3):
    return s * 2 * 4 * 5


def check(s=3):
    w, h = Fraction(1), Fraction(1)
    E = (w / 2, 2 * h)
    F = (w - (w - E[0]) * h / E[1], h)
    # G on BD: y = x·h/w, and on EC: y = 2h(w − x)/(w/2)
    x = 4 * h * w / (h + 4 * h)
    G = (x, x * h / w)
    area = (w - F[0]) * (h - G[1]) / 2
    return s / area * w * h

