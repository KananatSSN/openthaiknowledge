"""ข้อ 18 — f and g are sinh and cosh: f(x + y) = f(x)g(y) + g(x)f(y).

``check`` compares the four options at several points."""
from math import exp

PARAMS = {'sx': 1}                              # f(sx·x + y)
ANSWER = '1'
VARIANTS = [{'sx': -1}]


def solve(sx=1):
    return {1: '1', -1: '3'}[sx]


def check(sx=1):
    def f(t):
        return (exp(t) - exp(-t)) / 2

    def g(t):
        return (exp(t) + exp(-t)) / 2
    opts = (lambda x, y: f(x) * g(y) + g(x) * f(y), lambda x, y: f(x) * g(x) + f(y) * g(y),
         lambda x, y: g(x) * f(y) - f(x) * g(y), lambda x, y: f(y) * g(y) - f(x) * g(x))
    P = ((0.3, 1.1), (-0.7, 0.4), (1.5, -0.2))
    return ', '.join(str(i) for i, o in enumerate(opts, 1) if all(abs(o(x, y) - f(sx * x + y)) < 1e-9 for x, y in P))
