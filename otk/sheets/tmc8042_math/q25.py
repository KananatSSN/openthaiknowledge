"""ข้อ 25 — log_d c = 1/2 − 1/5 − 1/4 = 1/20, so log_c d = 20.

``check`` takes d = 2 and computes c; t is log_{abc} d."""
from math import log

PARAMS = {'t': 2}
ANSWER = 20
VARIANTS = [{'t': 1}]


def solve(t=2):
    return 1 / (1 / t - 1 / 5 - 1 / 4)


def check(t=2):
    d = 2.0
    c = d ** (1 / t) / d ** (1 / 5) / d ** (1 / 4)
    assert c > 1
    return round(log(d) / log(c), 9)
