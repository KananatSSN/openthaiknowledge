"""ข้อ 15 — f(x) = (x² + 1)(1 + ⁴√(x³))(x⁴ − 1): at x₀ = 1 the last factor is 0, so f′(1) = 2·2·4 = 16.

``solve`` uses the product rule for general x₀; ``check`` a central difference.
"""

PARAMS = {"x0": 1.0}
ANSWER = 16.0
VARIANTS = [{"x0": 2.0}, {"x0": 0.5}, {"x0": 1.5}]
TOL = 1e-6


def solve(x0=1.0):
    u, du = x0 * x0 + 1, 2 * x0
    v, dv = 1 + x0 ** 0.75, 0.75 * x0 ** -0.25
    w, dw = x0 ** 4 - 1, 4 * x0 ** 3
    return du * v * w + u * dv * w + u * v * dw


def check(x0=1.0):
    def f(x):
        return (x * x + 1) * (1 + x ** 0.75) * (x ** 4 - 1)

    h = 1e-5
    return (f(x0 + h) - f(x0 - h)) / (2 * h)
