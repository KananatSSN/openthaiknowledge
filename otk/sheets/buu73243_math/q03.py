"""ข้อ 3 — Σ(2/√(n + 2) − 2/√(n + 2 + k)) (k = 2) telescopes: Sₙ = 2/√3 + 2/√4 − 2/√(n + 3) − 2/√(n + 4) → 1 + 2/√3, ลู่เข้า.

The answer is (S₁₀, the sum). ``check`` adds the first ten terms directly, and for the sum adds 10⁵ terms and the vanishing
leftover terms.
"""

import math

PARAMS = {"k": 2}
VARIANTS = [{"k": 1}, {"k": 3}, {"k": 5}]
TOL = 1e-9


def solve(k=2):
    head = sum(2 / math.sqrt(j) for j in range(3, 3 + k))
    s10 = head - sum(2 / math.sqrt(j) for j in range(13, 13 + k))
    return (s10, head)


def check(k=2):
    def term(n):
        return 2 / math.sqrt(n + 2) - 2 / math.sqrt(n + 2 + k)

    s10 = sum(term(n) for n in range(1, 11))
    big = 10 ** 5
    total = sum(term(n) for n in range(1, big + 1)) + sum(2 / math.sqrt(big + 2 + j) for j in range(1, k + 1))
    return (s10, total)


ANSWER = solve()
