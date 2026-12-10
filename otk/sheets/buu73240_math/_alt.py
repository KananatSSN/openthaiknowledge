"""Σ(−1)^{n+1} b/(dn + e)^p: absolutely convergent iff p > 1; conditionally convergent iff 0 < p ≤ 1 (alternating series test:
the terms decrease to 0); divergent iff p ≤ 0 (the terms do not tend to 0).

``verdict`` reads it off p; ``verdict_numeric`` checks the terms at n = 10¹⁸ and the growth of Σ|aₙ| (``_verdict``).
"""

from ._verdict import by_growth


def verdict(p):
    return "absolute" if p > 1 else ("conditional" if p > 0 else "diverges")


def verdict_numeric(term):
    if abs(term(1e18)) > 1e-6:
        return "diverges"
    return "absolute" if by_growth(term) == "converges" else "conditional"
