"""ข้อ 23 — B + 3C = 2, so B = 2, C = 0 and A = 4.

``check`` shoots all six arrows; s is the sum."""
from itertools import product

PARAMS = {'s': 32}
ANSWER = 8
VARIANTS = [{'s': 31}]


def solve(s=32):
    fit = [(6 - b - c) * b + c for b in range(7) for c in range(7 - b) if b + 3 * c == s - 30]
    return fit[0] if len(fit) == 1 else None


def check(s=32):
    found = {tuple(sorted(t)) for t in product((5, 6, 8), repeat=6) if sum(t) == s}
    t, = found
    return t.count(5) * t.count(6) + t.count(8)

