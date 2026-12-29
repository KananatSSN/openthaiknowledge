"""ข้อ 19 — x > 1 is needed, and x + 3 ≥ x² − x then gives 1 < x ≤ 3; log of base √3 maps this onto (0, 2].

``check`` tests a grid of x and keeps the log values."""
from math import log, sqrt

PARAMS = {'c': 3, 'base': 3}
ANSWER = '(0, 2]'
VARIANTS = [{'c': 8, 'base': 2}, {'base': 9}]


def solve(c=3, base=3):
    top = 1 + sqrt(1 + c)
    return f'(0, {round(2 * log(top) / log(base), 9):g}]'


def check(c=3, base=3):
    xs = [i / 1000 for i in range(1, 20000) if i != 1000]
    S = [x for x in xs if (x + c) / (x - 1) > 0 and log((x + c) / (x - 1)) / log(x) >= 1 - 1e-12]
    T = [log(x) / log(sqrt(base)) for x in S]
    assert 0 < min(T) < 0.01            # x comes as near to 1 as we like, without reaching it
    return f'(0, {round(max(T), 9):g}]'
