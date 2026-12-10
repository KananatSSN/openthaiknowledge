"""ข้อ 7 — y = ∫ x^(1/3)/3 dx = x^(4/3)/4 + C; through (8, 10): 16/4 + C = 10, C = 6, so the curve passes (0, 6).

The answer is y(0). ``check`` integrates the slope from 0 to x₁ by Simpson's rule."""

PARAMS = {'x1': 8, 'y1': 10}
ANSWER = 6
TOL = 1e-6
VARIANTS = [{'y1': 0}, {'x1': 27}, {'x1': 1, 'y1': 2}]


def solve(x1=8, y1=10):
    return y1 - x1 ** (4 / 3) / 4


def check(x1=8, y1=10):
    f = lambda x: x ** (1 / 3) / 3
    n, h = 20000, x1 / 20000
    s = f(0) + f(x1) + sum((4 if i % 2 else 2) * f(i * h) for i in range(1, n))
    return y1 - s * h / 3
