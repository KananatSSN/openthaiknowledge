"""ข้อ 3 — p + p/2 + p/4 + … = 2p.

``check`` draws the triangles by their midpoints, with p = 1."""
from math import dist, sqrt

PARAMS = {'share': 0.5}                         # where the new corner stands on each side
ANSWER = 2
VARIANTS = [{'share': 1 / 3}]


def solve(share=0.5):
    r = sqrt(1 - 3 * share * (1 - share))
    return 1 / (1 - r)


def check(share=0.5):
    T = [(0, 0), (1 / 3, 0), (1 / 6, sqrt(3) / 6)]
    s = 0
    for _ in range(100):
        s += sum(dist(p, q) for p, q in zip(T, T[1:] + T[:1]))
        T = [tuple(a + share * (b - a) for a, b in zip(p, q)) for p, q in zip(T, T[1:] + T[:1])]
    return s
