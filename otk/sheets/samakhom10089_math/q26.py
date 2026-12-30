"""ข้อ 26 — BE + DC = 2BC + (CA + AB)/3 = (5/3)BC, whose length is 10/3.

``check`` measures several triangles with BC = 2; t is the fraction 1/3."""
from math import hypot

PARAMS = {'t': 1 / 3}
ANSWER = 10 / 3
VARIANTS = [{'t': 1 / 4}]


def solve(t=1 / 3):
    return 2 * (2 - t)


def check(t=1 / 3):
    lengths = set()
    for A in ((0.3, 1.0), (-1.0, 2.5), (4.0, 0.7)):
        B, C = (0.0, 0.0), (2.0, 0.0)
        D = [B[i] + t * (A[i] - B[i]) for i in (0, 1)]
        E = [C[i] + t * (A[i] - C[i]) for i in (0, 1)]
        lengths.add(round(hypot(*(E[i] - B[i] + C[i] - D[i] for i in (0, 1))), 9))
    assert len(lengths) == 1
    return lengths.pop()
