"""ข้อ 16 — (1), (2) and (4) hold; the mean is (2ⁿ − 1)/(n · 2ⁿ), not over n².

``check`` computes each measure for several even n; p is the power of n in statement (3)."""
from fractions import Fraction
from math import isclose, prod
from statistics import median

PARAMS = {'p': 2}
ANSWER = 3
VARIANTS = [{'p': 1}]


def solve(p=2):
    return 4 if p == 1 else 3


def check(p=2):
    good = [True] * 4
    for n in (4, 6, 10, 14):
        data = [Fraction(1, 2 ** k) for k in range(1, n + 1)]
        good[0] &= median(data) == Fraction(3, 2 ** (n // 2 + 2))
        good[1] &= (max(data) + min(data)) / 2 == Fraction(2 ** n + 2, 2 ** (n + 2))
        good[2] &= sum(data) / n == Fraction(2 ** n - 1, n ** p * 2 ** n)
        good[3] &= isclose(float(prod(data)) ** (1 / n), 2 ** (-(n + 1) / 2), rel_tol=1e-9)
    return sum(good)
