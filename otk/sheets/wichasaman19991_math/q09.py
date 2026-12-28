"""ข้อ 9 — a₁₀₀ = S₁₀₀ − S₉₉ = 2(100² − 99²) = 2·199 = 398.

Sₙ = kn². ``check`` rebuilds the terms one by one from the partial sums."""

PARAMS = {'k': 2, 'n': 100}
ANSWER = 398
VARIANTS = [{'k': 3}, {'n': 51}, {'k': 5, 'n': 20}]


def solve(k=2, n=100):
    return k * (2 * n - 1)


def check(k=2, n=100):
    terms, total = [], 0
    for i in range(1, n + 1):
        terms.append(k * i * i - total)
        total += terms[-1]
    return terms[-1]
