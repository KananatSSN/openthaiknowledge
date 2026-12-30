"""ข้อ 22 — Each fold doubles the number of triangles.

``check`` cuts the triangles in two; n is the 4 folds."""
from fractions import Fraction

PARAMS = {'n': 4}
ANSWER = 16
VARIANTS = [{'n': 3}]


def solve(n=4):
    return 2 ** n


def check(n=4):
    parts = [((0, 4), (0, 0), (4, 4)), ((4, 0), (4, 4), (0, 0))]   # the right angle first
    for _ in range(n - 1):
        cut = []
        for a, b, c in parts:
            m = (Fraction(b[0] + c[0], 2), Fraction(b[1] + c[1], 2))
            cut += [(m, a, b), (m, c, a)]
        parts = cut
    return len(set(parts))

