"""ข้อ 24 — the parts are x^(5/2), −x^(3/2) and x.

``check`` compares slopes of the options."""
PARAMS = {'k': 1}                               # the constant at the end of f′
ANSWER = '1'
VARIANTS = [{'k': 0}]


def solve(k=1):
    return {1: '1', 0: '4'}[k]


def check(k=1):
    options = (lambda x: x ** 2.5 - x ** 1.5 + x, lambda x: 2.5 * x ** 2.5 - 1.5 * x ** 1.5 + x,
               lambda x: 2.5 * x ** 2.5 - 1.5 * x ** 1.5, lambda x: x ** 2.5 - x ** 1.5)
    h = 1e-5
    return ', '.join(str(i) for i, o in enumerate(options, 1) if all(
        abs((o(x + h) - o(x - h)) / (2 * h) - (2.5 * x ** 1.5 - 1.5 * x ** 0.5 + k)) < 1e-6 for x in (0.5, 1, 4)))
