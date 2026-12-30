"""ข้อ 8 — 2.5 · 2.5 · 1 + 1.5 · 2.5 · 0.6 = 6.25 + 2.25 = 8.5.

``check`` takes the two missing blocks away from the full box; h is the height of the upper part."""
PARAMS = {'h': 0.6}
ANSWER = 8.5
TOL = 1e-09
VARIANTS = [{'h': 0.4}]


def solve(h=0.6):
    return round(6.25 + 3.75 * h, 9)


def check(h=0.6):
    return round(2.5 * 2.5 * (1 + h) - 2 * 0.5 * 2.5 * h, 9)

