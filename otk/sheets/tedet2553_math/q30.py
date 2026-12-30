"""ข้อ 30 — a = 4, b = 3, c = 2, d = 6.

``check`` tries all orders; k is the factor 4 of d."""
from itertools import permutations

PARAMS = {'k': 4}
ANSWER = 40
VARIANTS = [{'k': 5}]


def solve(k=4):
    out = set()
    for a in range(3, 6):
        for f in range(a + 1, 7):
            for c in range(1, a - 1):
                for e in range(1, a - c):
                    rest = {1, 2, 3, 4, 5, 6} - {a, f, c, e}
                    if e != c and len(rest) == 2:
                        b, d = min(rest), max(rest)
                        if a + b < c + d:
                            out.add(a + 2 * b + 3 * c + k * d)
    return out.pop() if len(out) == 1 else None


def check(k=4):
    out = [a + 2 * b + 3 * c + k * d for a, b, c, d, e, f in permutations(range(1, 7)) if a + b < c + d and c + e < a < f]
    return out[0] if len(out) == 1 else None
