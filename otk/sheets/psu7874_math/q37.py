"""ข้อ 37 — the differences dₙ = aₙ − aₙ₋₁ satisfy d₂ = 1 and dₙ = dₙ₋₁ + n, so dₙ = n(n + 1)/2 − 2 and a₂₀₂₅ = 1 + Σ dₘ; its
units digit is 7.

The answer is the units digit of a_N. ``check`` runs the recurrence."""

PARAMS = {'N': 2025, 'a1': 1, 'a2': 2}
ANSWER = 7
VARIANTS = [{'N': 100}, {'a2': 5}, {'N': 7, 'a1': 3}]


def solve(N=2025, a1=1, a2=2):
    d2 = a2 - a1
    # d_m = d2 + Σ_{k=3}^{m} k = d2 + m(m + 1)/2 − 3
    total = a1 + sum(d2 + m * (m + 1) // 2 - 3 for m in range(2, N + 1))
    return total % 10


def check(N=2025, a1=1, a2=2):
    x, y = a1, a2
    for n in range(3, N + 1):
        x, y = y, 2 * y - x + n
    return (y if N >= 2 else x) % 10
