"""ข้อ 26 — ordered (x, y, z) from 1-6 with sum 13: by inclusion-exclusion C(12, 2) − 3·C(6, 2) = 66 − 45 = 21.

The answer is the count. ``check`` lists the triples."""

PARAMS = {'faces': 6, 'total': 13}
ANSWER = 21
VARIANTS = [{'total': 10}, {'total': 7}, {'faces': 4, 'total': 8}]


def solve(faces=6, total=13):
    from math import comb
    return sum((-1) ** j * comb(3, j) * comb(total - 1 - faces * j, 2) for j in range(4) if total - 1 - faces * j >= 2)


def check(faces=6, total=13):
    from itertools import product
    return sum(1 for t in product(range(1, faces + 1), repeat=3) if sum(t) == total)
