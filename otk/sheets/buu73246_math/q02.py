"""ข้อ 2 — Σ (1/√n − 1/√(n + 2)) telescopes with step 2: Sₙ = 1 + 1/√2 − 1/√(n + 1) − 1/√(n + 2) → 1 + 1/√2, ลู่เข้า.

The answer is (S₁₀, sum) = (1 + 1/√2 − 1/√11 − 1/√12, 1 + 1/√2). ``check`` adds the terms; for the sum it adds back the k tail terms 1/√(n + j) of a far
partial sum (n = 10⁶).
"""

import math

PARAMS = {"k": 2}
ANSWER = (1 + 1 / math.sqrt(2) - 1 / math.sqrt(11) - 1 / math.sqrt(12), 1 + 1 / math.sqrt(2))
VARIANTS = [{"k": 1}, {"k": 3}, {"k": 4}]
TOL = 1e-6


def solve(k=2):
    """Step k: Sₙ = Σ_{j=1}^{k} 1/√j − Σ_{j=1}^{k} 1/√(n + j)."""
    head = sum(1 / math.sqrt(j) for j in range(1, k + 1))
    return (head - sum(1 / math.sqrt(10 + j) for j in range(1, k + 1)), head)


def check(k=2):
    def partial(n):
        return sum(1 / math.sqrt(i) - 1 / math.sqrt(i + k) for i in range(1, n + 1))

    n = 10 ** 6
    return (partial(10), partial(n) + sum(1 / math.sqrt(n + j) for j in range(1, k + 1)))
