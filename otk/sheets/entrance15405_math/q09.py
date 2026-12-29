"""ข้อ 9 — ½(2 · 0.3010 − 0.6990) = −0.0485.

``check`` finds the base from log 2 and takes the logarithm."""
from math import exp, log, sqrt

PARAMS = {'q': (4, 5)}
ANSWER = -0.0485
VARIANTS = [{'q': (5, 4)}]
TOL = 2e-3


def solve(q=(4, 5)):
    v = {4: 2 * 0.3010, 5: 0.6990}
    return (v[q[0]] - v[q[1]]) / 2


def check(q=(4, 5)):
    b = exp(log(10) / (0.3010 + 0.6990))        # log_b 10 = 1
    return log(sqrt(q[0] / q[1])) / log(b)
