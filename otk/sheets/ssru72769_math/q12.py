"""ข้อ 9 — Σaₖ converges (so |aₖ| ≤ M) and Σ|bₖ| converges ⇒ Σ|aₖbₖ| ≤ MΣ|bₖ| converges, so Σaₖbₖ converges.

A proof item; the answer records the verdict for aₖ = (−1)ᵏ/k and bₖ = 1/kᵖ (p = 2): Σ (−1)ᵏ/k^(1+p) converges (for 1 + p > 0).
``solve`` decides by p; ``check`` compares averaged partial sums at 10⁴ and 10⁵.
"""

PARAMS = {"p": 2.0}
ANSWER = "converges"
VARIANTS = [{"p": 0.5}, {"p": -0.5}, {"p": -1.5}]
NOTE = "A proof; recorded as the verdict for one pair aₖ, bₖ (the variants with p ≤ 1 drop the absolute convergence of Σbₖ)."


def solve(p=2.0):
    return "converges" if 1 + p > 0 else "diverges"


def check(p=2.0):
    s, part = 0.0, {}
    for k in range(1, 10 ** 5 + 2):
        s += (-1) ** k / k ** (1 + p)
        part[k] = s
    a1 = (part[10 ** 4] + part[10 ** 4 + 1]) / 2
    a2 = (part[10 ** 5] + part[10 ** 5 + 1]) / 2
    return "converges" if abs(a1 - a2) < 1e-3 and abs(part[10 ** 5] - part[10 ** 5 + 1]) < 1 else "diverges"
