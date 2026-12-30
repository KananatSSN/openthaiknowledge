"""ข้อ 15 — 72 cm².

``check`` counts square centimetres; w is the length of the lowest side and t the height of the top part."""
from math import isqrt

PARAMS = {'w': 6, 't': 4}
ANSWER = 12
VARIANTS = [{'w': 16, 't': 4}]


def solve(w=6, t=4):
    area = w * 2 + (w + 2) * 3 + (w + 3) * t
    side = isqrt(2 * area)
    assert side * side == 2 * area
    return side


def check(w=6, t=4):
    cells = {(x, y) for y in range(5 + t) for x in range(w + (0 if y < 2 else 2 if y < 5 else 3))}
    return next(s for s in range(1, 100) if s * s == 2 * len(cells))

