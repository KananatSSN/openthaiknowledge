"""ข้อ 12.2 — N ⊴ G₂: for y = φ(g), yφ(k)y⁻¹ = φ(gkg⁻¹) ∈ N (φ is onto).

A proof item; the answer records the claim's truth for the test bed (``_iso``: G₁ = D₄ in S₄, φ conjugation by (1 2)). ``check`` goes
through every normal subgroup K of G₁.
"""

from ._iso import is_normal, is_subgroup, pairs  # noqa: F401

PARAMS = {"G": "D4"}
ANSWER = True
VARIANTS = [{"G": "S4"}, {"G": "A4"}, {"G": "S3"}]
NOTE = "A proof; recorded as the claim's truth for an isomorphism by conjugation, over every normal subgroup of D₄."


def solve(G="D4"):
    return True


def check(G="D4"):
    return all(is_normal(N, G2) for K, N, G2 in pairs(G))
