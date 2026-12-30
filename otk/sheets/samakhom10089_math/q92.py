"""ข้อ 92 — Σ(2k − 1)(42 − 2k) for k = 1, …, 20: 86 · 210 − 840 − 4 · 2870 = 5740.

``check`` adds the terms; n is the number of terms."""
PARAMS = {'n': 20}
ANSWER = 5740
VARIANTS = [{'n': 15}]


def solve(n=20):
    # (2k − 1)(2n + 2 − 2k)
    return (4 * n + 6) * n * (n + 1) // 2 - (2 * n + 2) * n - 4 * n * (n + 1) * (2 * n + 1) // 6


def check(n=20):
    total, a, b = 0, 1, 2 * n
    while b > 0:
        total += a * b
        a, b = a + 2, b - 2
    return total
