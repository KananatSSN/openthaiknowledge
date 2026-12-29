"""ข้อ 17 — Σ(n³ + 2n²) = 820² + 2 · 22140 = 716680.

``check`` adds the terms."""
PARAMS = {'n': 40}
ANSWER = 716680
VARIANTS = [{'n': 20}]


def solve(n=40):
    return (n * (n + 1) // 2) ** 2 + n * (n + 1) * (2 * n + 1) // 3


def check(n=40):
    return sum(k * k * (k + 2) for k in range(1, n + 1))
