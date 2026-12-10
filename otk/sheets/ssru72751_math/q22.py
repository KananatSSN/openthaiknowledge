"""ข้อ 9.1 — H ≤ G: ab⁻¹ ∈ H ⇔ Ha = Hb (Ha = Hb ⇒ a ∈ Hb ⇒ ab⁻¹ ∈ H; ab⁻¹ = h ⇒ Ha = Hhb = Hb).

A proof item; the answer records the claim's truth in the chosen group (S₄). ``check`` tests both directions for every subgroup and
every a, b.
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
    for H in {closure([a, b], n) for a in els for b in els}:
        for a in els:
            Ha = {compose(h, a) for h in H}
            for b in els:
                if (compose(a, inverse(b)) in H) != (Ha == {compose(h, b) for h in H}):
                    return False
    return True
