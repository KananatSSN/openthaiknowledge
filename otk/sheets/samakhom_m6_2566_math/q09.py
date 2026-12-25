"""ข้อ 9 — B is not empty and lies in C and D; D ⊂ {1, 2} has a member outside C, so D = {1, 2} and B = {2}: the sum is 1.

``inside`` and ``outside`` are the 2 (in C) and 3 (not in D). ``check`` tries all sets."""
from itertools import product

PARAMS = {'inside': 2, 'outside': 3}
ANSWER = 1
VARIANTS = [{'inside': 1}, {'inside': 3, 'outside': 1}, {'inside': 3, 'outside': 2}]


def solve(inside, outside):
    return 6 - inside - outside


def check(inside, outside):
    S = [{k for k in (1, 2, 3) if m >> k & 1} for m in range(0, 16, 2)]
    out = set()
    for A, B, C, D in product(S, repeat=4):
        if A < B < C and B < D and D != C and D != A and not D <= C and inside in C and outside not in D:
            out.add(sum(D - (B & C)))
    return out.pop() if len(out) == 1 else None
