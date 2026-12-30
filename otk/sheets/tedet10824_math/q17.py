"""ข้อ 17 — Cutting a cube from a corner keeps the surface: 2(96 + 20h) = 392.

``check`` tries every height; s is the surface 392."""
from fractions import Fraction

PARAMS = {'s': 392}
ANSWER = 453
VARIANTS = [{'s': 432}]


def solve(s=392):
    h = Fraction(s - 192, 40)
    return 96 * h - 27


def check(s=392):
    for h in range(4, 60):
        faces = 2 * 96 + 2 * 12 * h + 2 * 8 * h - 3 * 9 + 3 * 9
        if faces == s:
            return 12 * 8 * h - 3 ** 3
    return None

