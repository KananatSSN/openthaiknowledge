"""ข้อ 23 — a₁ = S₁ = −3, a₂ = S₂ − S₁ = −1 and d = 2, so d + a₁a₂ = 5.

``check`` uses aₙ = 2n − 1 − k."""

PARAMS = {'k': 4}
ANSWER = 5
VARIANTS = [{'k': 6}, {'k': 3}, {'k': -2}]


def solve(k=4):
    def s(n):
        return n * n - k * n
    a1, a2 = s(1), s(2) - s(1)
    return a2 - a1 + a1 * a2


def check(k=4):
    a = [2 * n - 1 - k for n in range(1, 20)]
    assert all(sum(a[:n]) == n * n - k * n for n in range(1, 20))
    return a[1] - a[0] + a[0] * a[1]
