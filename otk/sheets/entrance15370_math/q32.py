"""ข้อ 32 — F(x) = 15x² + 2, F′(1) = 30 = f′(5) · g′(1) = 5f′(5).

``check`` takes a quotient of values of f near 5."""
PARAMS = {'k': 5}                               # the integral is kx³ + 2x + c
ANSWER = 6
TOL = 1e-6
VARIANTS = [{'k': 10}, {'k': 1}]


def solve(k=5):
    return 6 * k / 5


def check(k=5):
    def back(y):                                # x with x³ + 2x + 2 = y
        lo, hi = 0.0, 5.0
        for _ in range(100):
            m = (lo + hi) / 2
            lo, hi = (m, hi) if m ** 3 + 2 * m + 2 < y else (lo, m)
        return lo

    def f(y):
        return 3 * k * back(y) ** 2 + 2
    return (f(5 + 1e-4) - f(5 - 1e-4)) / 2e-4
