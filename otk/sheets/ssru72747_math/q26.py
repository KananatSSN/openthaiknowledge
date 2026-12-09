"""ข้อ 18 — if gNg⁻¹ ⊆ N for every g, then (Nh)(Nk) = N(hk): NhNk = N(hNh⁻¹)hk ⊆ NNhk = Nhk, and Nhk = (Ne·h)(Nk) ⊆ NhNk.

A proof item; the answer records the claim's truth in the chosen group (S₄). ``check`` goes through every subgroup N of G with
gNg⁻¹ ⊆ N and compares the coset products as sets for every h, k.
"""

from otk.sheets.ssru72745_math._grp import closure, compose, inverse
from otk.sheets.ssru72745_math.q28 import _group

PARAMS = {"G": "S4"}
ANSWER = True
VARIANTS = [{"G": "S3"}, {"G": "D4"}, {"G": "A4"}]
NOTE = "A proof; recorded as the claim's truth in S₄, checked over all its normal subgroups."


def solve(G="S4"):
    return True


def check(G="S4"):
    n, els = _group(G)
    subs = {closure([a, b], n) for a in els for b in els}
    for N in subs:
        if not all(compose(compose(g, x), inverse(g)) in N for g in els for x in N):
            continue
        for h in els:
            Nh = {compose(x, h) for x in N}
            for k in els:
                Nk = {compose(x, k) for x in N}
                if {compose(a, b) for a in Nh for b in Nk} != {compose(x, compose(h, k)) for x in N}:
                    return False
    return True
