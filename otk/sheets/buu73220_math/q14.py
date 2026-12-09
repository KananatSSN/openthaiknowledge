"""ข้อ 14 — Σ c/((n + 2)(n + 1)) (c = 2) = c Σ (1/(n + 1) − 1/(n + 2)): Sₙ = c(1/2 − 1/(n + 2)) = n/(n + 2) for c = 2 → 1.

The answer is (S₁₀, limit) = (10/12, 1). ``check`` adds the terms; for the limit it adds back the tail c/(n + 2) of a far
partial sum.
"""

PARAMS = {"c": 2.0}
ANSWER = (10 / 12, 1.0)
VARIANTS = [{"c": 1.0}, {"c": 6.0}, {"c": -2.0}]
TOL = 1e-9


def solve(c=2.0):
    return (c * (0.5 - 1 / 12), c / 2)


def check(c=2.0):
    def partial(n):
        return sum(c / ((k + 2) * (k + 1)) for k in range(1, n + 1))

    n = 10 ** 6
    return (partial(10), partial(n) + c / (n + 2))
