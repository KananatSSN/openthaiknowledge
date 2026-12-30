"""ข้อ 28 — Three squares 48, two triangles 8√3 less two circles 2π, and the wall of the hole 8π: 48 + 8√3 + 6π, so 65.

``check`` adds the parts numerically and finds the whole numbers again; e is the edge 4."""
from math import pi, sqrt

PARAMS = {'e': 4}
ANSWER = 65
VARIANTS = [{'e': 6}]


def solve(e=4):
    # two triangles: e²√3/2; circles −2π and wall 2πe
    return 3 * e * e + e * e // 2 + 3 + 2 * e - 2


def check(e=4):
    height = sqrt(e * e - e * e / 4)
    assert height / 3 > 1                                     # the hole fits
    total = 3 * e * e + 2 * (e * height / 2 - pi) + 2 * pi * e
    found = [3 * e * e + b + 3 + d for b in range(0, 60) for d in range(-20, 60) if abs(3 * e * e + b * sqrt(3) + d * pi - total) < 1e-9]
    assert len(found) == 1
    return found[0]
