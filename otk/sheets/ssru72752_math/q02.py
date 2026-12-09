"""ข้อ 1.2 — G abelian, φ an endomorphism, H = {h : φ(h⁻²) = e}: e ∈ H and φ((ab⁻¹)⁻²) = φ(a⁻²)φ(b²) = e for a, b ∈ H (G abelian), so H ≤ G.

A proof item; the answer records "holds" for every endomorphism x ↦ kx of (Z_n, +) and of Z₂ × Z₄ (n = 12). ``check`` builds H and
tests the subgroup criterion.
"""

from itertools import product

PARAMS = {"n": 12}
ANSWER = "holds"
VARIANTS = [{"n": 8}, {"n": 9}, {"n": 30}]
NOTE = "A proof; recorded as the claim's truth for every endomorphism of Z_12 and of Z₂ × Z₄."


def solve(n=12):
    return "holds"


def check(n=12):
    for k in range(n):
        H = {h for h in range(n) if k * (-2 * h) % n == 0}
        if 0 not in H or any((a - b) % n not in H for a in H for b in H):
            return "fails"
    els = list(product(range(2), range(4)))
    for M in product(els, repeat=2):                     # φ(1, 0) = M[0], φ(0, 1) = M[1]
        def phi(x, M=M):
            return ((x[0] * M[0][0] + x[1] * M[1][0]) % 2, (x[0] * M[0][1] + x[1] * M[1][1]) % 4)

        if any(phi(((a[0] + b[0]) % 2, (a[1] + b[1]) % 4)) != tuple((s + t) % m for s, t, m in zip(phi(a), phi(b), (2, 4)))
               for a in els for b in els):
            continue
        H = {h for h in els if phi(((-2 * h[0]) % 2, (-2 * h[1]) % 4)) == (0, 0)}
        if (0, 0) not in H or any(((a[0] - b[0]) % 2, (a[1] - b[1]) % 4) not in H for a in H for b in H):
            return "fails"
    return "holds"
