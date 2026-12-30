"""ข้อ 2 — (x² − x)² = 1: x² − x = 1 has two real roots with sum 1 and x² − x = −1 has none.

``check`` finds the real roots by sign changes and exact zeros; k is the constant 1."""
PARAMS = {'k': 1}
ANSWER = 1
VARIANTS = [{'k': 1 / 64}]


def solve(k=1):
    # x² − x = −√k has two more real roots when √k < 1/4
    return 1 if k > 1 / 16 else 2


def check(k=1):
    def f(x):
        return x ** 4 - 2 * x ** 3 + x * x - k
    total, xs = 0.0, [j / 32 + 0.001 for j in range(-320, 321)]
    for a, b in zip(xs, xs[1:]):
        if f(a) * f(b) < 0:
            up = f(b) > 0
            for _ in range(60):
                x = (a + b) / 2
                a, b = (a, x) if (f(x) > 0) == up else (x, b)
            total += a
    return round(total, 9)
