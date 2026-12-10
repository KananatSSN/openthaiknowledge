"""ข้อ 12.2 — if x² = e for every x then G is abelian: ab = a(ab)²b = (aa)(ba)(bb) = ba.

A proof item; the answer records "abelian" for the groups of order n (n = 4). ``check`` enumerates every group table of order n with
x² = e and tests commutativity.
"""

from ._grp import tables

PARAMS = {"n": 4}
ANSWER = "abelian"
VARIANTS = [{"n": 2}, {"n": 6}, {"n": 1}]
NOTE = "A proof; recorded as the verdict for every group of order 4 with x² = e (checked by enumerating their tables)."


def solve(n=4):
    return "abelian"


def check(n=4):
    tabs = tables(n, diag=0)
    return "abelian" if all(T[a][b] == T[b][a] for T in tabs for a in range(n) for b in range(n)) else "not abelian"
