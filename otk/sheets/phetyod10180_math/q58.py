"""ข้อ 58 — f′(x) = g(x): 2(x + 1) = x + 3 at x = 1; (f∘g)′ = 2(x + 4) = 10 there.

``check`` works with numerical derivatives; k is the constant of g."""
PARAMS = {'k': 3}
ANSWER = 10
VARIANTS = [{'k': 5}]
TOL = 1e-4


def solve(k=3):
    x = k - 2
    return 2 * (x + k + 1)


def check(k=3):
    h = 1e-4

    def f(x):
        return (x + 1) ** 2 - 2

    def slope(u, x):
        return (u(x + h) - u(x - h)) / (2 * h)
    lo, hi = -50.0, 50.0
    for _ in range(60):
        x = (lo + hi) / 2
        lo, hi = (x, hi) if slope(f, x) < x + k else (lo, x)
    return slope(lambda t: f(t + k), lo)
