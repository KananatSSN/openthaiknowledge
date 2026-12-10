"""ข้อ 29 — (A) Σ sin((2n − 1)π/2)/nᵖ, (B) its absolute values, (C) Σ cos(nπ)/nᵖ, (D) its absolute values (p = 1).

sin((2n − 1)π/2) = (−1)^{n+1} and cos nπ = (−1)ⁿ, so A and C are alternating p-series (convergent for p > 0)
and B, D are the p-series, divergent for p ≤ 1: ("B", "D"). ``check`` compares tails S(2N) − S(N).
"""

import math

PARAMS = {"p": 1.0}
ANSWER = ("B", "D")
VARIANTS = [{"p": 2.0}, {"p": 0.5}, {"p": 1.5}]


def solve(p=1.0):
    return ("B", "D") if p <= 1 else ()


def check(p=1.0):
    terms = {"A": lambda n: math.sin((2 * n - 1) * math.pi / 2) / n ** p,
             "B": lambda n: abs(math.sin((2 * n - 1) * math.pi / 2) / n ** p),
             "C": lambda n: math.cos(n * math.pi) / n ** p, "D": lambda n: abs(math.cos(n * math.pi) / n ** p)}
    n = 100000
    return tuple(k for k, t in terms.items() if abs(sum(t(j) for j in range(n + 1, 2 * n + 1))) > 0.3)
