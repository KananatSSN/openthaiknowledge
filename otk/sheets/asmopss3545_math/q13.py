"""ข้อ 13 — f′(x) = x² + 7x and f(x) = x³/3 + 7x²/2 + 5.

``check`` integrates (x − t)f″(t) with Simpson's rule."""
PARAMS = {'x': 6}
ANSWER = 203
VARIANTS = [{'x': 3}]


def solve(x=6):
    return x ** 3 / 3 + 7 * x ** 2 / 2 + 5


def check(x=6):
    def g(t):
        return (x - t) * (2 * t + 7)
    return 5 + x / 6 * (g(0) + 4 * g(x / 2) + g(x))
