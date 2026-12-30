"""ข้อ 26 — The upper six cubes can all stand apart: 20 + 16 + 24 = 60 faces.

``check`` tries every place of the upper cubes; s is the surface 240."""
from fractions import Fraction
from itertools import combinations

PARAMS = {'s': 240}
ANSWER = 24
VARIANTS = [{'s': 300}]


def solve(s=240):
    return 6 * Fraction(s, 20 + 16 + 24)


def check(s=240):
    base = [(r, c) for r in range(4) for c in range(r, 4)]
    def rim(cells):
        return sum((r + a, c + b) not in cells for r, c in cells for a, b in ((0, 1), (0, -1), (1, 0), (-1, 0)))
    most = max(2 * len(base) + rim(set(base)) + rim(set(top)) for top in combinations(base, 16 - len(base)))
    return Fraction(6 * s, most)

