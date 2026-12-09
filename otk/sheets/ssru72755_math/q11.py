"""ข้อ 2.1 — φ(a) = diag(k₁a, k₂a) ((1, 1): aI) from (Z, +) to (M₂(Z), +): additive, so a homomorphism; Ker φ = {0} (unless k₁ = k₂ = 0).

The answer is (verdict, d with Ker φ = dZ, 0 for {0}). ``check`` tests additivity and collects the kernel on −30…30.
"""

from math import gcd

PARAMS = {"k": (1, 1)}
ANSWER = ("homomorphism", 0)
VARIANTS = [{"k": (0, 0)}, {"k": (2, 3)}, {"k": (0, 5)}]


def solve(k=(1, 1)):
    return ("homomorphism", 1 if k == (0, 0) else 0)


def check(k=(1, 1)):
    def phi(a):
        return (k[0] * a, k[1] * a)

    xs = range(-30, 31)
    hom = all(phi(a + b) == (phi(a)[0] + phi(b)[0], phi(a)[1] + phi(b)[1]) for a in xs for b in xs)
    g = 0
    for a in xs:
        if phi(a) == (0, 0):
            g = gcd(g, a)
    return ("homomorphism" if hom else "not a homomorphism", g)
