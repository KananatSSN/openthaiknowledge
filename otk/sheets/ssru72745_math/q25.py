"""ข้อ 17.1 — |G| = 3: by Lagrange a subgroup has order 1 or 3, so the subgroups are {e} and G.

The answer is the subgroup orders. ``check`` enumerates every group table of order n and its subgroups by brute force.
"""

from ._grp import closed_subsets, tables

PARAMS = {"n": 3}
ANSWER = (1, 3)
VARIANTS = [{"n": 2}, {"n": 5}, {"n": 1}]


def solve(n=3):
    """n prime (or 1): the divisors of n."""
    return tuple(d for d in range(1, n + 1) if n % d == 0)


def check(n=3):
    found = {tuple(sorted(len(S) for S in closed_subsets(T))) for T in tables(n)}
    return found.pop() if len(found) == 1 else None
