"""ข้อ 2 — A ∪ B = B and A ∩ B = A are members of C; A itself need not be a subset of C.

``check`` tests pairs of sets."""
from itertools import combinations

PARAMS = {'inside': True}                       # A ⊂ B
ANSWER = '(2), (3)'
VARIANTS = [{'inside': False}]


def solve(inside=True):
    return '(2), (3)' if inside else 'ไม่มี'


def check(inside=True):
    S = [frozenset(c) for k in range(4) for c in combinations(range(3), k)]
    good = [True] * 3
    for a in S:
        for b in S:
            if a <= b or not inside:
                C = {a, b}
                good = [g and v for g, v in zip(good, (a <= C, a | b in C, a & b in C))]
    return ', '.join(f'({i})' for i, v in enumerate(good, 1) if v) or 'ไม่มี'
