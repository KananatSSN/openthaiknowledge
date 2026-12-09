"""ข้อ 15 — Σ (1/(n + 1)ᵖ − 1/nᵖ) (p = 2) telescopes: Sₙ = 1/(n + 1)ᵖ − 1 → −1, ลู่เข้า.

The answer is (S₁₀, limit) = (1/121 − 1, −1). ``check`` adds the terms directly and extrapolates the tail (Sₙ + 1 ~ n^{−p}).
"""

PARAMS = {"p": 2.0}
ANSWER = (1 / 121 - 1, -1.0)
VARIANTS = [{"p": 1.0}, {"p": 3.0}, {"p": 0.5}]
TOL = 1e-6


def solve(p=2.0):
    return (1 / 11 ** p - 1, -1.0)


def check(p=2.0):
    def partial(n):
        return sum(1 / (k + 1) ** p - 1 / k ** p for k in range(1, n + 1))

    s10 = partial(10)
    n = 200000
    tail = partial(n) - 1 / (n + 1) ** p      # removes the leading remainder
    return (s10, tail)
