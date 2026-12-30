"""ข้อ 35 — The chain rule gives 3^(ln(x² + 1)) · ln 3 · 2x/(x² + 1).

``check`` compares the options with a difference quotient; b is the base 3 (options written with ln b)."""
from math import exp, log

PARAMS = {'b': 3}
ANSWER = '3'
VARIANTS = [{'b': exp(1)}]


def solve(b=3):
    # for b = e the factor ln b is 1, so options 1, 3 and 4 agree
    return '3' if abs(log(b) - 1) > 1e-9 else '1, 3, 4'


def check(b=3):
    def y(x):
        return b ** log(x * x + 1)
    options = {'1': lambda x: 2 * x * y(x) / (x * x + 1), '2': lambda x: y(x) / (x * x + 1),
               '3': lambda x: 2 * x * log(b) * y(x) / (x * x + 1), '4': lambda x: 2 * x * y(x) / (x * x + 1) / log(b)}
    h = 1e-5
    return ', '.join(k for k, f in options.items()
                     if all(abs(f(x) - (y(x + h) - y(x - h)) / (2 * h)) < 1e-6 for x in (-2, -0.4, 0.7, 1.9)))
