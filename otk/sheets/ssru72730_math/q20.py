"""ข้อ 6.1 (digest 20) — Σ_{n≥1} x^{2n−1}/(n − 1)! = xΣ(x²)^m/m! = xe^{x²} (from the eˣ series; the n = 0 term is undefined).

The answer is the sum at x = 0.5, 1. ``check`` adds 80 terms.
"""

import math

PARAMS = {"k": 1.0}
XS = (0.5, 1.0)
VARIANTS = [{"k": 2.0}, {"k": -1.0}, {"k": 0.5}]
TOL = 1e-12


def solve(k=1.0):
    """Σ k^{n−1}x^{2n−1}/(n − 1)! = x e^{kx²}."""
    return tuple(x * math.exp(k * x * x) for x in XS)


def check(k=1.0):
    return tuple(sum(k ** (n - 1) * x ** (2 * n - 1) / math.factorial(n - 1) for n in range(1, 80)) for x in XS)


ANSWER = solve()
