"""ข้อ 37 — f = x⁴ + 3x³, g(x + 1) = (x + 1)²(x + 4); at −2: (4 · 2 − (−8)(−3))/4 = −4.

The printed key gives 23, which does not follow. ``check`` differentiates h numerically."""
PARAMS = {'b': 9}
ANSWER = -4
VARIANTS = [{'b': 12}]
TOL = 1e-4


def solve(b=9):
    x, c = -2, b / 3
    f, df = x ** 4 + c * x ** 3, 4 * x ** 3 + b * x * x
    u = x + 1
    g, dg = u ** 3 + c * u * u, 3 * u * u + 2 * c * u
    return (df * g - f * dg) / g ** 2


def check(b=9):
    def f(x):
        return x ** 4 + b * x ** 3 / 3

    def h(x):
        return f(x) / (f(x + 1) / (x + 1))
    e = 1e-5
    return (h(-2 + e) - h(-2 - e)) / (2 * e)
