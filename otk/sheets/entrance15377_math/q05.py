"""ข้อ 5 — the ellipse has b = 3 from the focus (0, −3) and c = 3√3, so a = 6; the chord through a focus is 2b²/a.

``check`` adds distances to the foci along x = c."""
from math import hypot, sqrt

PARAMS = {'four_p': 12, 'c2': 27}
ANSWER = 3
VARIANTS = [{'c2': 16}, {'four_p': 8, 'c2': 12}]


def solve(four_p=12, c2=27):
    b2 = (four_p / 4) ** 2
    return 2 * b2 / sqrt(b2 + c2)


def check(four_p=12, c2=27):
    c = sqrt(c2)
    total = 2 * hypot(c, four_p / 4)
    lo, hi = 0.0, 100.0
    for _ in range(100):
        y = (lo + hi) / 2
        lo, hi = (y, hi) if y + hypot(2 * c, y) < total else (lo, y)
    return 2 * lo
