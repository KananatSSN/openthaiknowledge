"""ข้อ 7 — (x² − 2x)² = 4: x² − 2x = 2 has the real roots 1 ± √3, x² − 2x = −2 has none: the sum is 2.

``check`` finds the real roots on a grid with exact zeros and sign changes; k is the constant 4."""
PARAMS = {'k': 4}
ANSWER = 2
VARIANTS = [{'k': 1}]


def solve(k=4):
    # x² − 2x = −√k has 0, 1 or 2 real roots as √k is above, at or below 1
    return 2 + (0 if k > 1 else 1 if k == 1 else 2)


def check(k=4):
    def f(x):
        return x ** 4 - 4 * x ** 3 + 4 * x * x - k
    total, xs = 0.0, [j / 64 for j in range(-640, 641)]
    for a, b in zip(xs, xs[1:]):
        if f(a) == 0:
            total += a
        elif f(a) * f(b) < 0:
            up = f(b) > 0
            for _ in range(60):
                x = (a + b) / 2
                a, b = (a, x) if (f(x) > 0) == up else (x, b)
            total += a
    return round(total, 9)
