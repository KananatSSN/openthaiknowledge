"""ข้อ 10.1 — N, M ⊴ G ⇒ N ∩ M ⊴ G (an intersection of subgroups is a subgroup, and g(N ∩ M)g⁻¹ ⊆ gNg⁻¹ ∩ gMg⁻¹ ⊆ N ∩ M).

A proof item; the answer records the claim's truth in the chosen group (S₄). ``check`` takes every pair of normal subgroups.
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
    for N in normal:
        for M in normal:
            K = N & M
            if any(compose(a, inverse(b)) not in K for a in K for b in K):
                return False
            if any(compose(compose(g, x), inverse(g)) not in K for g in els for x in K):
                return False
    return True
