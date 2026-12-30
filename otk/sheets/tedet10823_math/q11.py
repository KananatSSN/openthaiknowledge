"""ข้อ 11 — 4 · 3 · 3.5² = 147.

``check`` takes the area as the change of the volume; d is the 7."""
PARAMS = {'d': 7}
ANSWER = 147
TOL = 1e-09
VARIANTS = [{'d': 5}]


def solve(d=7):
    return 3 * d * d


def check(d=7):
    h = 1e-5
    r = d / 2
    return round((4 * r ** 3 * ((1 + h) ** 3 - (1 - h) ** 3)) / (2 * h * r), 4)

