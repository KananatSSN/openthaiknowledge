"""ข้อ 4 — The angle at C is right, AB = 14.5 and OC = 7.25.

``check`` uses coordinates; b is BC."""
from math import hypot

PARAMS = {'b': 10.5}
ANSWER = 7.25
VARIANTS = [{'b': 24}]


def solve(b=10.5):
    return (100 + b * b) ** 0.5 / 2


def check(b=10.5):
    # C = (0, 0), A = (10, 0), B = (0, b): the point with equal distances from all three
    x, y = 5, b / 2
    assert abs(hypot(x - 10, y) - hypot(x, y - b)) < 1e-12
    return hypot(x, y)
