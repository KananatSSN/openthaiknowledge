"""ข้อ 24 — the integrand is d/dx[(x² − 1)f(x)], so the integral is 24 f(5) − 3 f(2) = 24 · 11 − 3 · 2 = 258 (f meets 3x − 4 at
2 and 5).

The answer is the integral. ``check`` picks a concrete polynomial through those points and integrates by
Simpson's rule."""

PARAMS = {'m': 3, 'c': -4, 'x1': 2, 'x2': 5}
ANSWER = 258
TOL = 1e-6
VARIANTS = [{'m': 1, 'c': 0}, {'x1': 1, 'x2': 3}, {'m': -2, 'c': 7, 'x1': 0, 'x2': 4}]


def solve(m=3, c=-4, x1=2, x2=5):
    g = lambda x: m * x + c
    return (x2 * x2 - 1) * g(x2) - (x1 * x1 - 1) * g(x1)


def check(m=3, c=-4, x1=2, x2=5):
    f = lambda x: m * x + c + 2 * (x - x1) * (x - x2)
    fp = lambda x: m + 2 * (2 * x - x1 - x2)
    h = lambda x: 2 * x * f(x) + (x * x - 1) * fp(x)
    n, step = 2000, (x2 - x1) / 2000
    s = h(x1) + h(x2) + sum((4 if i % 2 else 2) * h(x1 + i * step) for i in range(1, n))
    return s * step / 3
