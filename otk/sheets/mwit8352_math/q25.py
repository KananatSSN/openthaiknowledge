"""ข้อ 25 — concentric circles whose radii differ by 12: the circumferences differ by 2π·12 ≈ 75.4, nearest option 80.

The answer is the nearest option. ``check`` measures two circles' perimeters as many-sided polygons.
"""

import math

PARAMS = {"gap": 12, "options": (40, 60, 80, 100, 120)}
ANSWER = 80
VARIANTS = [{"gap": 5}, {"gap": 15}, {"gap": 20}]


def solve(gap=12, options=(40, 60, 80, 100, 120)):
    d = 2 * math.pi * gap
    return min(options, key=lambda o: abs(o - d))


def check(gap=12, options=(40, 60, 80, 100, 120)):
    def perim(r, n=100000):
        return n * 2 * r * math.sin(math.pi / n)

    d = perim(30 + gap) - perim(30)
    return min(options, key=lambda o: abs(o - d))
