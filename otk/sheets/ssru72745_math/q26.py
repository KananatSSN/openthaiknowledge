"""ข้อ 17.2 — G of order 3 is cyclic: for a ≠ e, ⟨a⟩ ≠ {e} is a subgroup, so ⟨a⟩ = G (both a and b generate).

A "show that" item; the answer records the number of generators (n − 1 for prime n). ``check`` enumerates every group table of
order n and counts the elements whose powers fill the group.
"""

from ._grp import order, tables

PARAMS = {"n": 3}
ANSWER = 2
VARIANTS = [{"n": 2}, {"n": 5}, {"n": 1}]
NOTE = "A 'show that' item; recorded as the number of generators."


def solve(n=3):
    return n - 1 if n > 1 else 1


def check(n=3):
    found = {sum(1 for x in range(n) if order(T, x) == n) for T in tables(n)}
    return found.pop() if len(found) == 1 else None
