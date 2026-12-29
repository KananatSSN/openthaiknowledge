"""ข้อ 32 — 1 − 1/f(x) = 1 − 1/(x² + 2), so f(x) = x² + 2, f′(1) = 2 and f(2) = 6.

``check`` solves for f at each point and measures the slope."""
PARAMS = {'c': 2, 'at': 1}
ANSWER = 6
VARIANTS = [{'c': 5}, {'at': 3}]
TOL = 1e-6


def solve(c=2, at=1):
    return (2 * at) ** 2 + c


def check(c=2, at=1):
    def f(x):
        return 1 / (1 - (x * x + c - 1) / (x * x + c))
    h = 1e-4
    return f((f(at + h) - f(at - h)) / (2 * h))
