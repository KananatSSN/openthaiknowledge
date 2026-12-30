"""ข้อ 8 — 1/2 with 1/2 and 5/6 with 1/6. The answer is the option number.

``check`` compares shaded and white parts; o lists shaded and all parts."""
from fractions import Fraction
from itertools import combinations

PARAMS = {'o': [(8, 16), (1, 4), (10, 12), (4, 8), (1, 6)]}
ANSWER = 2
VARIANTS = [{'o': [(1, 4), (10, 12), (4, 8), (1, 6), (8, 16)]}]


def solve(o=[(8, 16), (1, 4), (10, 12), (4, 8), (1, 6)]):
    v = [Fraction(*x) for x in o]
    good = [k for k, x in enumerate(v, 1) if not any(j != k and x + y == 1 for j, y in enumerate(v, 1))]
    assert len(good) == 1
    return good[0]


def check(o=[(8, 16), (1, 4), (10, 12), (4, 8), (1, 6)]):
    left = dict(enumerate(o, 1))
    for j, k in combinations(range(1, 6), 2):
        if j in left and k in left:
            (a, b), (c, d) = left[j], left[k]
            # shaded part of one is the white part of the other
            if a * d == (d - c) * b:
                del left[j], left[k]
    return list(left)[0] if len(left) == 1 else None

