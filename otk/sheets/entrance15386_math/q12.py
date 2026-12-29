"""ข้อ 12 — f takes every real value and f + g needs x > 1, so (−∞, 1] is left.

``check`` samples both sets."""
from math import log10, sqrt

PARAMS = {'c': 1}                               # f(x) = log √(x − c)
ANSWER = '4'
VARIANTS = [{'c': 0}]


def solve(c=1):
    # c = 0: the domain is x ≥ 1, and 1 itself is in it
    return {1: '4', 0: '3'}[c]


def check(c=1):
    ys = [k / 8 for k in range(-40, 41)]
    got = set()
    for v in ys:
        x = c + 10 ** (2 * v)                   # f(x) = v
        assert abs(log10(sqrt(x - c)) - v) < 1e-6
        if not (v > c and v > 0 and log10(v) >= 0):
            got.add(v)
    said = ({v for v in ys if 0 <= v < 1}, {v for v in ys if 0 <= v <= 1}, {v for v in ys if v < 1}, {v for v in ys if v <= 1})
    return ', '.join(str(i) for i, s in enumerate(said, 1) if s == got)
