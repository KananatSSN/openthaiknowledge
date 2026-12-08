"""ข้อ 29 — (A) Σ sin(nπ)/nᵖ, (B) Σ|sin(nπ)/nᵖ|, (C) Σ cos(nπ)/nᵖ, (D) Σ|cos(nπ)/nᵖ| (p = 1): which diverge?

sin(nπ) = 0, so A and B are 0; C is the alternating p-series (converges for p > 0); D is the p-series,
divergent for p ≤ 1. The answer is the tuple of divergent labels: ("D",). ``check`` compares the tails
S(2N) − S(N) of each series.
"""

import math

PARAMS = {"p": 1.0}
ANSWER = ("D",)
VARIANTS = [{"p": 2.0}, {"p": 0.5}, {"p": 1.5}]


def solve(p=1.0):
    return ("D",) if p <= 1 else ()


def check(p=1.0):
    terms = {"A": lambda n: math.sin(n * math.pi) / n ** p, "B": lambda n: abs(math.sin(n * math.pi) / n ** p),
             "C": lambda n: math.cos(n * math.pi) / n ** p, "D": lambda n: abs(math.cos(n * math.pi) / n ** p)}
    n = 100000
    return tuple(k for k, t in terms.items() if abs(sum(t(j) for j in range(n + 1, 2 * n + 1))) > 0.3)
