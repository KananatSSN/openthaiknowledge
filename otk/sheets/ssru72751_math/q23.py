"""ข้อ 9.2 — Ng = gN ⇒ gNg⁻¹ ⊆ N: gn = n′g for some n′, so gng⁻¹ = n′ ∈ N.

A proof item; the answer records the claim's truth in the chosen group (S₄). ``check`` tests every subgroup N and every g.
"""

from otk.sheets.ssru72745_math._grp import closure, compose, inverse
from otk.sheets.ssru72745_math.q28 import _group

PARAMS = {"G": "S4"}
ANSWER = True
VARIANTS = [{"G": "S3"}, {"G": "D4"}, {"G": "A4"}]
NOTE = "A proof; recorded as the claim's truth in S₄, checked over all its subgroups."


def solve(G="S4"):
    return True


def check(G="S4"):
    n, els = _group(G)
    for N in {closure([a, b], n) for a in els for b in els}:
        for g in els:
            if {compose(x, g) for x in N} == {compose(g, x) for x in N}:
                if any(compose(compose(g, x), inverse(g)) not in N for x in N):
                    return False
    return True
