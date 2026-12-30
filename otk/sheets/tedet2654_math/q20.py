"""ข้อ 20 — 9 cubes below, one place of height 3 and one of height 2.

``check`` tests all heights; f is the front view and s the side view."""
from itertools import product

PARAMS = {'f': (1, 2, 3), 's': (3, 2, 1)}
ANSWER = 12
VARIANTS = [{'f': (1, 3, 3), 's': (3, 2, 1)}]


def solve(f=(1, 2, 3), s=(3, 2, 1)):
    return 9 + sum((v - 1) * max(f.count(v), s.count(v)) for v in (2, 3))


def check(f=(1, 2, 3), s=(3, 2, 1)):
    best = 99
    for h in product((1, 2, 3), repeat=9):
        if tuple(max(h[c::3]) for c in range(3)) == f and tuple(max(h[3 * r:3 * r + 3]) for r in range(3)) == s:
            best = min(best, sum(h))
    return best

