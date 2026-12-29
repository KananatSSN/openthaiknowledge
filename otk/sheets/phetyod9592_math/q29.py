"""ข้อ 29 — F(x) = log_x 60, so F(59) = log 60/log 59 = 1.004 > 1; F decreases and the two identities fail.

``check`` adds the three logarithms and tests the other statements."""
from math import log

PARAMS = {'t': 59}
ANSWER = 1.0041218795774642
VARIANTS = [{'t': 50}]


def solve(t=59):
    return log(60) / log(t)


def check(t=59):
    def F(x):
        return sum(1 / log(x, b) for b in (3, 4, 5))
    assert F(3) < F(2)
    assert abs(F(6) - F(2) - F(3)) > 0.1 and abs(F(5) - F(2) * F(3)) > 0.1
    return F(t)
