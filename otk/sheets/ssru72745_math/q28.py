"""ข้อ 18 — if gNg⁻¹ ⊆ N for every g, then gN = Ng: x = gn ∈ gN gives xg⁻¹ = gng⁻¹ ∈ N, so x ∈ Ng; the other inclusion uses g⁻¹.

A proof item; the answer records that the implication holds in the chosen group (S₄). ``check`` goes through every subgroup N of G
(closures of pairs of elements), and for those with gNg⁻¹ ⊆ N tests gN = Ng for every g.
"""

from ._grp import closure, compose, cycle, inverse, symmetric

PARAMS = {"G": "S4"}
ANSWER = True
VARIANTS = [{"G": "S3"}, {"G": "D4"}, {"G": "A4"}]
NOTE = "A proof; recorded as the implication's truth in S₄, checked over all its subgroups."


def _group(G):
    if G == "S3":
        return 3, symmetric(3)
    if G == "S4":
        return 4, symmetric(4)
    if G == "D4":
        return 4, sorted(closure([cycle(4, 1, 2, 3, 4), cycle(4, 1, 3)], 4))
    return 4, sorted(closure([cycle(4, 1, 2, 3), cycle(4, 2, 3, 4)], 4))      # A4


def solve(G="S4"):
    return True


def check(G="S4"):
    n, els = _group(G)
    subs = {closure([a, b], n) for a in els for b in els}
    for N in subs:
        if all(compose(compose(g, x), inverse(g)) in N for g in els for x in N):
            if any({compose(g, x) for x in N} != {compose(x, g) for x in N} for g in els):
                return False
    return True
