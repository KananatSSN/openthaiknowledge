"""ข้อ 31 — f(x) = 4x³ + 5x²: f′(x) = 12x² + 10x.

The answer is f′'s coefficients (x², x, 1). ``solve`` uses the power rule; ``check`` differences f numerically and fits."""

PARAMS = {'a': 4, 'b': 5}
ANSWER = (12, 10, 0)
VARIANTS = [{'a': 2}, {'b': -3}, {'a': 1, 'b': 1}]


def solve(a=4, b=5):
    return (3 * a, 2 * b, 0)


def check(a=4, b=5):
    f = lambda x: a * x ** 3 + b * x * x
    d = lambda x: (f(x + 1e-5) - f(x - 1e-5)) / 2e-5
    c = d(0)
    p, m = d(1), d(-1)
    A = (p + m - 2 * c) / 2
    return (round(A), round(p - A - c), round(c))
