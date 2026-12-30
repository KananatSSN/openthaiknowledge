"""ข้อ 10 — A = 8 and B = 15.

``check`` takes the others from all children; g lists the bags."""
PARAMS = {'g': (1, 2, 2, 3, 1, 1, 1, 3, 1, 1, 2, 2, 1, 2, 1)}
ANSWER = 23
VARIANTS = [{'g': (1, 2, 2, 3, 1, 1, 1, 3, 1, 1, 2, 2, 1, 2, 1, 1)}]


def solve(g=(1, 2, 2, 3, 1, 1, 1, 3, 1, 1, 2, 2, 1, 2, 1)):
    return g.count(1) + len(g)


def check(g=(1, 2, 2, 3, 1, 1, 1, 3, 1, 1, 2, 2, 1, 2, 1)):
    assert g.count(2) == 5 and g.count(3) == 2
    return 2 * len(g) - 5 - 2

