"""ข้อ 3.1 (digest 13) — Σ_{n≥0}(2^{2n+1} + 2·3ⁿ)/5^{n−1} = 5Σ(2(4/5)ⁿ + 2(3/5)ⁿ) = 5(10 + 5) = 75.

The answer is the sum. ``check`` adds 3000 terms (written as 5(2(4/5)ⁿ + 2(b/5)ⁿ) so the powers do not overflow).
"""

PARAMS = {"b": 3.0}
ANSWER = 75.0
VARIANTS = [{"b": 1.0}, {"b": 0.0}, {"b": 4.0}]
TOL = 1e-9


def solve(b=3.0):
    return 5 * (2 / (1 - 4 / 5) + 2 / (1 - b / 5))


def check(b=3.0):
    return sum(5 * (2 * 0.8 ** n + 2 * (b / 5) ** n) for n in range(3000))
