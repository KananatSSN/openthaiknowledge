"""ข้อ 12 — f′(x) = 3(x − 2)(x − 4), so f falls on (2, 4), and x⁴/4 − 3x³ + 12x² − 10x goes from 8 to 24.

``check`` finds the interval by scanning and integrates with Simpson's rule."""
PARAMS = {'c': 10}
ANSWER = 16
VARIANTS = [{'c': 8}]


def solve(c=10):
    def F(x):
        return x ** 4 / 4 - 3 * x ** 3 + 12 * x * x - c * x
    return F(4) - F(2)


def check(c=10):
    def f(x):
        return x ** 3 - 9 * x * x + 24 * x - c
    falls = [k for k in range(0, 80) if f((k + 1) / 10) < f(k / 10)]
    a, b = falls[0] / 10, (falls[-1] + 1) / 10
    return (b - a) / 6 * (f(a) + 4 * f((a + b) / 2) + f(b))
