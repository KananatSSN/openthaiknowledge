"""ข้อ 11 — f(x) = 8x^{5/4} + 3x^{4/3}: f′(x₀) = 10x₀^{1/4} + 4x₀^{1/3}; f′(1) = 14. ``check``: central difference."""

PARAMS = {"x0": 1.0}
ANSWER = 14.0
VARIANTS = [{"x0": 2.0}, {"x0": 0.5}, {"x0": 8.0}]
TOL = 1e-7


def solve(x0=1.0):
    return 10 * x0 ** 0.25 + 4 * x0 ** (1 / 3)


def check(x0=1.0):
    def f(x):
        return 8 * x ** 1.25 + 3 * x ** (4 / 3)

    h = 1e-5
    return (f(x0 + h) - f(x0 - h)) / (2 * h)
