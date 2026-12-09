"""ข้อ 26 — M ⊴ G and N ⊴ G ⇒ MN ⊴ G: g(mn)g⁻¹ = (gmg⁻¹)(gng⁻¹) ∈ MN, and MN is a subgroup since NM = MN.

A proof item; the answer records the claim's truth in the chosen group (S₄). ``check`` takes every pair of normal subgroups M, N and
tests that MN is a subgroup closed under conjugation.
"""

from otk.sheets.ssru72745_math._grp import closure, compose, inverse
from otk.sheets.ssru72745_math.q28 import _group

PARAMS = {"G": "S4"}
ANSWER = True
VARIANTS = [{"G": "S3"}, {"G": "D4"}, {"G": "A4"}]
NOTE = "A proof; recorded as the claim's truth in S₄, checked over all pairs of its normal subgroups."


def solve(G="S4"):
    return True


def check(G="S4"):
    n, els = _group(G)
    subs = {closure([a, b], n) for a in els for b in els}
    normal = [N for N in subs if all(compose(compose(g, x), inverse(g)) in N for g in els for x in N)]
    for M in normal:
        for N in normal:
            MN = {compose(m, x) for m in M for x in N}
            if any(compose(a, inverse(b)) not in MN for a in MN for b in MN):
                return False
            if any(compose(compose(g, x), inverse(g)) not in MN for g in els for x in MN):
                return False
    return True
