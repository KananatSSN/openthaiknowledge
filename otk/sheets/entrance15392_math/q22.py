"""ข้อ 22 — x² ln 3 < x ln 2 holds between 0 and ln 2/ln 3.

``check`` tests numbers in the four options."""
from math import exp, log

PARAMS = {'a': 3, 'b': 2}
ANSWER = '2'
VARIANTS = [{'a': 2, 'b': 3}]


def solve(a=3, b=2):
    return '2' if a > b else '4'


def check(a=3, b=2):
    r = log(2) / log(3)
    opts = (lambda x: x < r, lambda x: 0 < x < r, lambda x: x > r, lambda x: 0 < x < 1 / r)
    G = [k / 40 for k in range(-120, 121)]
    return ', '.join(str(i) for i, o in enumerate(opts, 1)
                     if all((exp(x * x * log(a)) < b ** x * (1 - 1e-13)) == o(x) for x in G))
