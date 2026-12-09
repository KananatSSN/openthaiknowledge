"""ข้อ 2 — Σ(1/ln(n + 1) − 1/ln(n + 1 + k)) (k = 2) telescopes: Sₙ = 1/ln 2 + 1/ln 3 − 1/ln(n + 2) − 1/ln(n + 3), and since
1/ln(n + 2) → 0 the series converges to 1/ln 2 + 1/ln 3.

The answer is (S₁₀, the sum). ``check`` adds the first ten terms directly, and for the sum adds 10⁵ terms and the vanishing
leftover terms.
"""

import math

PARAMS = {"k": 2}
VARIANTS = [{"k": 1}, {"k": 3}, {"k": 5}]
TOL = 1e-9


def solve(k=2):
    head = sum(1 / math.log(j) for j in range(2, k + 2))
    s10 = head - sum(1 / math.log(j) for j in range(12, 12 + k))
    return (s10, head)


def check(k=2):
    def term(n):
        return 1 / math.log(n + 1) - 1 / math.log(n + 1 + k)

    s10 = sum(term(n) for n in range(1, 11))
    big = 10 ** 5
    total = sum(term(n) for n in range(1, big + 1)) + sum(1 / math.log(big + 1 + j) for j in range(1, k + 1))
    return (s10, total)


ANSWER = solve()
