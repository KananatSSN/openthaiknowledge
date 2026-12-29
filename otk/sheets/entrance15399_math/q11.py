"""ข้อ 11 — f needs |x| ≥ 5 and g needs x ≥ 0, so h needs x ≥ 5; h ≥ 0 suits g.

``check`` tests halves."""
from math import sqrt

PARAMS = {'joined': False}                      # h is the product of two roots, or the single root
ANSWER = '1'
VARIANTS = [{'joined': True}]


def solve(joined=False):
    return '2' if joined else '1'


def check(joined=False):
    G = [k / 2 for k in range(-30, 31)]

    def h(x):
        if joined:
            return sqrt((x * x - 25) * 2 * x) if (x * x - 25) * 2 * x >= 0 else None
        return sqrt(x * x - 25) * sqrt(2 * x) if x * x >= 25 and x >= 0 else None
    D = [x for x in G if h(x) is not None and 2 * h(x) >= 0]
    opts = (lambda x: x >= 5, lambda x: -5 <= x <= 0 or x >= 5, lambda x: abs(x) >= 5, lambda x: x >= 0)
    return ', '.join(str(i) for i, o in enumerate(opts, 1) if D == [x for x in G if o(x)])
