"""ข้อ 12.1 — an isomorphism carries a cyclic group to a cyclic one: if G₁ = ⟨g⟩ then every φ(gᵏ) = φ(g)ᵏ, and φ is onto, so G₂ = ⟨φ(g)⟩.

A proof item; the answer records "holds" for groups of order n (n = 4). ``check`` goes through every pair of group tables of order n
and every isomorphism between them.
"""

from itertools import permutations

from otk.sheets.ssru72745_math._grp import order, tables

PARAMS = {"n": 4}
ANSWER = "holds"
VARIANTS = [{"n": 2}, {"n": 3}, {"n": 5}]
NOTE = "A proof; recorded as the claim's truth for every isomorphism between groups of order 4 (by enumeration)."


def solve(n=4):
    return "holds"


def check(n=4):
    tabs = tables(n)

    def cyclic(T):
        return any(order(T, x) == n for x in range(n))

    for T1 in tabs:
        if not cyclic(T1):
            continue
        for T2 in tabs:
            for rest in permutations(range(1, n)):
                f = (0,) + rest
                if all(f[T1[a][b]] == T2[f[a]][f[b]] for a in range(n) for b in range(n)) and not cyclic(T2):
                    return "fails"
    return "holds"
