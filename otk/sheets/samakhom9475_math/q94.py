"""ข้อ 94 — Triangles ABD and ACB are similar: AB/AC = AD/AB = BD/BC = 1/√2, so AC = 2AD = 2√3 and AB = √6.

``check`` puts the circle in the plane and meets the tangent with CD; bd is the length BD."""
from math import dist, sqrt

PARAMS = {'bd': 2 ** 0.5}
ANSWER = 6 ** 0.5
VARIANTS = [{'bd': 1}]


def solve(bd=2 ** 0.5):
    k = bd / 2               # AB = k·AC, AD = k·AB
    # AC − AD = √3
    return k * sqrt(3) / (1 - k * k)


def check(bd=2 ** 0.5):
    B, C = (0.0, 0.0), (2.0, 0.0)
    x = (bd * bd + 4 - 3) / 4
    D = (x, sqrt(bd * bd - x * x))
    # circle through B, C, D: centre (1, k)
    k = (D[0] ** 2 + D[1] ** 2 - 2 * D[0]) / (2 * D[1])
    # tangent at B: x + k·y = 0; line C + t(D − C)
    t = -C[0] / ((D[0] - C[0]) + k * (D[1] - C[1]))
    assert t > 1
    A = (C[0] + t * (D[0] - C[0]), C[1] + t * (D[1] - C[1]))
    return dist(A, B)
