"""ข้อ 87 — △ABC ≅ △EDC gives AC = EC = 15 and CD = CB = 7, so AD = 8.

``check`` compares the hypotenuses AB and ED."""
import math

PARAMS = {'ce': 15, 'cb': 7}
ANSWER = 8
VARIANTS = [{'ce': 20}, {'cb': 11}, {'ce': 9, 'cb': 4}]


def solve(ce=15, cb=7):
    return ce - cb


def check(ce=15, cb=7):
    ac, cd = ce, cb
    A, B, C, D, E = (0, ac), (cb, 0), (0, 0), (0, cd), (-ce, 0)
    assert math.isclose(math.dist(A, B), math.dist(E, D)) and math.dist(A, C) == math.dist(E, C)
    return math.dist(A, D)
