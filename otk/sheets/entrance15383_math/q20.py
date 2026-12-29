"""ข้อ 20 — the focus is 1/2 from the directrix, the height of the triangle: h²/√3.

``check`` finds the focus from equal distances and places B and C."""
from math import hypot, sqrt

PARAMS = {'a': -1}
ANSWER = 0.14433756729740643
VARIANTS = [{'a': -0.5}, {'a': 0.25}]


def solve(a=-1):
    return (1 / (2 * a)) ** 2 / sqrt(3)


def check(a=-1):
    # vertex to focus: the point (2, 4|a|) is as far from the focus as from the directrix
    p = next(k / 64 for k in range(1, 6400) if abs(hypot(2, 4 * abs(a) - k / 64) - 4 * abs(a) - k / 64) < 1e-9)
    half = 2 * p / sqrt(3)                      # half of BC
    assert abs(hypot(half, 2 * p) - 2 * half) < 1e-9
    return half * 2 * p
