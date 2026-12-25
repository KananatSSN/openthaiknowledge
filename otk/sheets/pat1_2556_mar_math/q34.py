"""ข้อ 34 — each fraction is 1/r and there are 1006 of them, so 1/r = 2 and r = ½. The numbers 1, 5, 12, 22 are n(3n − 1)/2, and
Σ n(3n − 1)/2·rⁿ⁻¹ = (1 + 2r)/(1 − r)³ = 2·8 = 16.

``last`` is the 2011 (the first index of the last fraction) and ``total`` the 2012. ``check`` adds the series."""
from fractions import Fraction

PARAMS = {'last': 2011, 'total': 2012}
ANSWER = 16
TOL = 1e-9
VARIANTS = [{'total': 3018}, {'last': 9, 'total': 20}, {'last': 5, 'total': 15}]


def solve(last, total):
    r = Fraction((last + 1) // 2, total)
    return (1 + 2 * r) / (1 - r) ** 3


def check(last, total):
    r = len(range(1, last + 1, 2)) / total
    a = [r ** k for k in range(8)]
    assert abs((a[0] + a[2]) / (a[1] + a[3]) * len(range(1, last + 1, 2)) - total) < 1e-6
    value, term, step = 0.0, 1, 4                        # 1, 5, 12, 22: the steps are 4, 7, 10, …
    for k in range(400):
        value += term * r ** k
        term += step
        step += 3
    return value
