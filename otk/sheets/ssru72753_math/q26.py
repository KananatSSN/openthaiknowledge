"""ข้อ 9.2 — |G| = n prime: by Lagrange the only subgroups are {e} and G, both normal.

A proof item; the answer records "holds" for every group of order n (n = 5). ``solve`` uses Lagrange (it holds for prime n);
``check`` enumerates the tables and tests every subgroup for normality.
"""

from otk.sheets.ssru72745_math._grp import closed_subsets, tables

PARAMS = {"n": 5}
ANSWER = "holds"
VARIANTS = [{"n": 2}, {"n": 3}, {"n": 6}]
NOTE = "A proof; recorded as the claim's truth for every group of order 5 (by enumerating their tables)."


def solve(n=5):
    prime = n > 1 and all(n % q for q in range(2, n))
    return "holds" if prime else "fails"


def check(n=5):
    for T in tables(n):
        inv = [next(y for y in range(n) if T[x][y] == 0) for x in range(n)]
        for H in closed_subsets(T):
            if any(T[T[g][h]][inv[g]] not in H for g in range(n) for h in H):
                return "fails"
    return "holds"
