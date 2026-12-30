"""ข้อ 16 — sin x ≤ tan x and cos x ≤ sin x give [π, 5π/4] ∪ [π/4, π/2), of total length π/2: the value is 2.

``check`` measures the solution set in small cells; left = False drops the first inequality."""
from math import cos, pi, sin, tan

PARAMS = {'left': True}
ANSWER = 2
VARIANTS = [{'left': False}]


def solve(left=True):
    # only cos x ≤ sin x: from π/4 to 5π/4
    return 2 if left else 1


def check(left=True):
    cells = 800
    good = 0
    for k in range(cells):
        x = 2 * pi * (k + 0.5) / cells
        middle = cos(x) + tan(x)
        good += (not left or sin(x) + cos(x) <= middle) and middle <= tan(x) + sin(x)
    return round(pi / (good * 2 * pi / cells), 9)
