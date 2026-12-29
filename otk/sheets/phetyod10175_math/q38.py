"""ข้อ 38 — KH = (3/4)(4u + 4v) − 2u = u + 3v with u ⊥ v: √(25 + 144) = 13.

``check`` uses coordinates."""
from math import dist, hypot

PARAMS = {'v': 4}
ANSWER = 13
VARIANTS = [{'v': 8}]


def solve(v=4):
    return hypot(5, 3 * v)


def check(v=4):
    L, M = (20, 0), (20, 4 * v)
    K = (L[0] / 2, 0)
    H = (M[0] * 3 / 4, M[1] * 3 / 4)
    return dist(K, H)
