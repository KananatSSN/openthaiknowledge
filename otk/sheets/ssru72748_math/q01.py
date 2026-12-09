"""ข้อ 1 — for a homomorphism φ : G₁ → G₂: φ(xy) = φ(x)φ(y), φ(x²) = φ(x)², φ(e₁) = e₂ and φ(x⁻¹) = φ(x)⁻¹ always hold; "φ(x⁻¹) = φ⁻¹(x)" is
false (φ⁻¹ need not exist, and when it does it differs from φ ∘ inverse).

``solve`` reads the properties; ``check`` tests them for every homomorphism x ↦ kx of (Z_n, +), with φ⁻¹(x) taken as the inverse map
where φ is bijective (the statement fails where it is not). The answer is the tuple of false options.
"""

from math import gcd

PARAMS = {"n": 6}
ANSWER = (5,)
VARIANTS = [{"n": 4}, {"n": 5}, {"n": 8}]


def solve(n=6):
    return (5,)


def check(n=6):
    stmts = {k: True for k in range(1, 6)}
    for k in range(n):
        def phi(x, k=k):
            return k * x % n

        xs = range(n)
        stmts[1] &= all(phi((x + y) % n) == (phi(x) + phi(y)) % n for x in xs for y in xs)
        stmts[2] &= all(phi(2 * x % n) == 2 * phi(x) % n for x in xs)
        stmts[3] &= phi(0) == 0
        stmts[4] &= all(phi(-x % n) == -phi(x) % n for x in xs)
        if gcd(k, n) == 1:
            kinv = next(j for j in range(n) if j * k % n == 1)
            stmts[5] &= all(phi(-x % n) == kinv * x % n for x in xs)
        else:
            stmts[5] = False
    return tuple(i for i, v in stmts.items() if not v)
