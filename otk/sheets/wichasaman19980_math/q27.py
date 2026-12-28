"""ข้อ 27 — f⁻¹(−1) = 2 leaves f(−2) = −2, and f(−1) = 1 gives a = −1, so 50 − 5 − 2 = 43.

``vals`` are f(−1), f(0), f(1); f(m) = −1. ``check`` searches all bijections of {−2, …, 2}."""
from itertools import permutations

PARAMS = {'vals': (1, 2, 0), 'm': 2}
ANSWER = 43
VARIANTS = [{'vals': (0, 1, 2)}, {'vals': (-2, 2, 1)}, {'m': -2}]


def solve(vals=(1, 2, 0), m=2):
    f = dict(zip((-1, 0, 1), vals)) | {m: -1}
    f[-m] = ({-2, -1, 0, 1, 2} - set(f.values())).pop()
    inverse = {y: x for x, y in f.items()}
    return 50 + 5 * inverse[1] + f[-2]


def check(vals=(1, 2, 0), m=2):
    A = (-2, -1, 0, 1, 2)
    found = {50 + 5 * A[p.index(1)] + p[0] for p in permutations(A)
             if p[1:4] == tuple(vals) and p[m + 2] == -1}
    assert len(found) == 1
    return found.pop()
