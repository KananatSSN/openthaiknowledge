"""ข้อ 22 — the ellipse has c = 1 and b = 3, which become the hyperbola's a and b.

``check`` finds the focus by distances and tests the four equations."""
from math import hypot, sqrt

PARAMS = {'a2': 10, 'b2': 9}
ANSWER = '1, 9'
VARIANTS = [{'b2': 6}, {'a2': 25}]


def solve(a2=10, b2=9):
    return f'{a2 - b2}, {b2}'


def check(a2=10, b2=9):
    # from the end of the short axis the distances to the foci add to 2√a2
    lo, hi = 0.0, 100.0
    for _ in range(200):
        c = (lo + hi) / 2
        lo, hi = (c, hi) if 2 * hypot(c, sqrt(b2)) < 2 * sqrt(a2) else (lo, c)
    half_axis = 2 * sqrt(b2) / 2
    return f'{round(lo * lo, 6):g}, {round(half_axis ** 2, 6):g}'
