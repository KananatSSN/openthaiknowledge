"""ข้อ 10 — Σ (−1)ᵏ arcsin(1/kᵖ) (p = 1): the terms decrease to 0 (Leibniz), but arcsin(1/k) ≥ 1/k, so Σ|terms| diverges: conditionally
convergent (p > 1: absolutely; p = 0: the terms are π/2, divergent).

A proof item; the answer records the classification. ``solve`` decides by p; ``check`` looks at the terms, the tail of Σ|terms|
between 10⁴ and 10⁵, and the averaged alternating partial sums at 10⁴ and 10⁵.
"""

import math

PARAMS = {"p": 1.0}
ANSWER = "conditionally convergent"
VARIANTS = [{"p": 2.0}, {"p": 0.5}, {"p": 0.0}]
NOTE = "A proof; recorded as the classification."


def solve(p=1.0):
    if p <= 0:
        return "divergent"
    return "absolutely convergent" if p > 1 else "conditionally convergent"


def check(p=1.0):
    def t(k):
        return math.asin(k ** -p)

    if t(10 ** 6) > 0.1:
        return "divergent"
    if sum(t(k) for k in range(10 ** 4, 10 ** 5)) < 0.01:
        return "absolutely convergent"
    s, part = 0.0, {}
    for k in range(1, 10 ** 5 + 2):
        s += (-1) ** k * t(k)
        part[k] = s
    a1 = (part[10 ** 4] + part[10 ** 4 + 1]) / 2
    a2 = (part[10 ** 5] + part[10 ** 5 + 1]) / 2
    return "conditionally convergent" if abs(a1 - a2) < 1e-3 else "divergent"
