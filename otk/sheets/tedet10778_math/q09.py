"""ข้อ 9 — 31 − 29.

``check`` tries all choices of weights; w is the 29 g."""
from itertools import combinations

PARAMS = {'w': 29}
ANSWER = 2
VARIANTS = [{'w': 27}]


def solve(w=29):
    return 0b11111 - w


def check(w=29):
    out = [31 - sum(c) for k in range(6) for c in combinations((1, 2, 4, 8, 16), k) if sum(c) == w]
    return out[0] if len(out) == 1 else None

