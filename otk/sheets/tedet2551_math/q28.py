"""ข้อ 28 — A = 4, C = 3, E = 3, B = 6 and D = 7.

``check`` tries all heights; p lists the heights seen from ⓐ (A–B, E, D–C)."""
from itertools import product

PARAMS = {'p': (6, 3, 7)}
ANSWER = 230
VARIANTS = [{'p': (5, 2, 7)}]


def solve(p=(6, 3, 7)):
    ab, e, dc = p
    A, C = 4, 3
    assert ab > A and dc > C and max(ab, e, dc) == 7
    return 10 * (A + C + e + ab + dc)


def check(p=(6, 3, 7)):
    out = {10 * (A + B + C + D + E) for A, B, C, D, E in product(range(8), repeat=5) if (A, max(D, E, B), C) == (4, 7, 3) and (max(A, B), E, max(D, C)) == p}
    return out.pop() if len(out) == 1 else None

