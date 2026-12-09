"""ข้อ 6 — for a subset H of a group G: (1) associativity is inherited: true. (2) fails for H = ∅ (vacuous hypothesis, not a subgroup);
(3) an identity of H satisfies e_H² = e_H, so e_H = e: false; (4), (5) depend on H.

``solve`` reads the facts; ``check`` tests each statement over every subset H of Z_n (n = 4). The answer is the tuple of statements
true for every H.
"""

from itertools import combinations

PARAMS = {"n": 4}
ANSWER = (1,)
VARIANTS = [{"n": 3}, {"n": 5}, {"n": 2}]


def solve(n=4):
    return (1, 5) if n <= 2 else (1,)                          # in Z₁, Z₂ every element is its own inverse


def check(n=4):
    subsets = [set(S) for k in range(n + 1) for S in combinations(range(n), k)]
    stmts = {k: True for k in range(1, 6)}
    for H in subsets:
        stmts[1] &= all((a + b + c) % n == (a + (b + c)) % n for a in H for b in H for c in H)
        if all((a - b) % n in H for a in H for b in H):
            stmts[2] &= bool(H) and 0 in H and all((a + b) % n in H for a in H for b in H)
        ids = [e for e in H if all((e + a) % n == a for a in H)]
        stmts[3] &= any(e != 0 for e in ids) if ids else True
        stmts[4] &= any(-a % n not in H for a in H)
        stmts[5] &= all(-a % n in H for a in H)
    return tuple(k for k, v in stmts.items() if v)
