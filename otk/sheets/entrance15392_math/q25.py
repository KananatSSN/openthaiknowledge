"""ข้อ 25 — f′(x) = x^(−2/3) + 4x^(−4/3) + 16x^(−5/3), at 8: 1/4 + 1/4 + 1/2.

``check`` takes a small difference."""
PARAMS = {'x': 8}
ANSWER = 1
VARIANTS = [{'x': 1}]
TOL = 1e-6


def solve(x=8):
    return x ** (-2 / 3) + 4 * x ** (-4 / 3) + 16 * x ** (-5 / 3)


def check(x=8):
    def f(t):
        return (3 * t ** (7 / 3) - 12 * t ** (5 / 3) - 24 * t ** (4 / 3)) / t ** 2
    h = 1e-4
    return (f(x + h) - f(x - h)) / (2 * h)
