"""ข้อ 5.1 — if x² = x for every x in a group G, then x = e for every x, so G is trivial — in particular abelian.

A proof item; the answer records "holds" for every group of order n ≤ N (N = 6). ``check`` enumerates the group tables and tests the
claim (only the trivial group meets the hypothesis).
"""

from otk.sheets.ssru72745_math._grp import tables

PARAMS = {"N": 6}
ANSWER = "holds"
VARIANTS = [{"N": 4}, {"N": 5}, {"N": 3}]
NOTE = "A proof; recorded as the claim's truth for every group of order at most 6 (by enumerating their tables)."


def solve(N=6):
    return "holds"


def check(N=6):
    for n in range(1, N + 1):
        for T in tables(n):
            if all(T[x][x] == x for x in range(n)) and any(T[a][b] != T[b][a] for a in range(n) for b in range(n)):
                return "fails"
    return "holds"
