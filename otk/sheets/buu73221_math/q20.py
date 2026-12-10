"""ข้อ 20 — Σ (−1)ⁿ(1/n + 1/(n + 1)) telescopes: Sₙ = −1 + (−1)ⁿ/(n + 1) → −1, ลู่เข้า.

The answer is (S₁₀, sum) = (−1 + 1/11, −1). ``check`` adds the terms directly (the sum from a far partial sum with its
last tail term removed).
"""

import math

PARAMS = {"k": 1}
ANSWER = (-1 + 1 / 11, -1.0)
VARIANTS = [{"k": 2}, {"k": 3}, {"k": 4}]
TOL = 1e-9


def solve(k=1):
    """For k = 1 the series telescopes; for any k both pieces have closed forms: Σ(−1)ⁿ/n = −ln 2 and
    Σ(−1)ⁿ/(n + k) = (−1)ᵏ(−ln 2 − Σ_{j≤k}(−1)ʲ/j)."""
    head = sum((-1) ** n / n for n in range(1, 11)) + sum((-1) ** n / (n + k) for n in range(1, 11))
    alt = -math.log(2)
    # Σ (−1)ⁿ/(n + k) = (−1)ᵏ(alt − Σ_{j≤k}(−1)ʲ/j)
    tail = (-1) ** k * (alt - sum((-1) ** j / j for j in range(1, k + 1)))
    return (head, alt + tail)


def check(k=1):
    def partial(n):
        return sum((-1) ** i * (1 / i + 1 / (i + k)) for i in range(1, n + 1))

    n = 10 ** 6
    return (partial(10), (partial(n) + partial(n + 1)) / 2)
