"""ข้อ 13 — B = 75°, so the area is ½ · 20² · sin 45° sin 60°/sin 75° = 200√3/(√3 + 1).

``check`` finds the height of B above AC."""
from math import pi, sqrt, tan

PARAMS = {'b': 20}
ANSWER = 126.79491924311228
VARIANTS = [{'b': 10}, {'b': 6}]


def solve(b=20):
    return b * b / 2 * sqrt(3) / (sqrt(3) + 1)


def check(b=20):
    lo, hi = 0.0, 100.0
    for _ in range(200):
        h = (lo + hi) / 2                       # the foot cuts AC into h/tan 45° and h/tan 60°
        lo, hi = (h, hi) if h / tan(pi / 4) + h / tan(pi / 3) < b else (lo, h)
    return b * lo / 2
