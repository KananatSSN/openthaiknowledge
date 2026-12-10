"""ข้อ 2 — an isomorphism φ : G → G′ is a bijective homomorphism and gives G ≅ G′, but G ⊆ G′ need not hold: option (2) is false.

``solve`` reads the definition; ``check`` tests each statement on the isomorphism k ↦ e^{2πik/n} from (Z_n, +) to the n-th roots of
unity. The answer is the tuple of false options.
"""

import cmath
import math

PARAMS = {"n": 4}
ANSWER = (2,)
VARIANTS = [{"n": 2}, {"n": 3}, {"n": 6}]


def solve(n=4):
    return (2,)


def check(n=4):
    G = list(range(n))
    H = [cmath.exp(2j * math.pi * k / n) for k in range(n)]

    def phi(k):
        return H[k]

    def idx(z):
        return min(range(n), key=lambda j: abs(H[j] - z))

    hom = all(abs(phi((a + b) % n) - phi(a) * phi(b)) < 1e-9 for a in G for b in G)
    inj = len({idx(phi(a)) for a in G}) == n
    surj = {idx(phi(a)) for a in G} == set(range(n))
    stmts = {1: hom and inj and surj, 2: all(any(abs(a - h) < 1e-9 for h in H) for a in G), 3: hom, 4: inj, 5: surj}
    return tuple(i for i, v in stmts.items() if not v)
