"""ข้อ 27 — (x + 1)f = 2x − 1, so f′ = 3/(x + 1)² = 3/4.

``check`` takes a small quotient."""
PARAMS = {'b': -1}                              # the integral is x² + bx + c
ANSWER = 0.75
TOL = 1e-7
VARIANTS = [{'b': 0}, {'b': 5}]


def solve(b=-1):
    return (2 - b) / 4


def check(b=-1):
    def f(x):
        return (2 * x + b) / (x + 1)
    return (f(1 + 1e-5) - f(1 - 1e-5)) / 2e-5
