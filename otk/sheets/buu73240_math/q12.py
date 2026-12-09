"""ข้อ 12 — Σ(x + c)ⁿ/(2n^q) (c = 3, q = 1): radius 1 about −c; at x = −c − 1 the series Σ(−1)ⁿ/(2n) converges (alternating),
at x = −c + 1 it is Σ1/(2n), divergent: the interval is −4 ≤ x < −2.

The answer is (left end, right end, left included?, right included?). ``check`` takes the radius from the root test at
n = 10⁶ and tests the end points numerically (terms → 0 for the alternating end, growth of Σ1/(2n^q) for the other).
"""

import math

from otk.sheets.buu73246_math._conv import root

from ._verdict import by_growth

PARAMS = {"c": 3.0, "q": 1.0}
ANSWER = (-4.0, -2.0, True, False)
VARIANTS = [{"c": 0.0}, {"q": 2.0}, {"c": -1.0, "q": 0.5}]
TOL = 1e-4
NOTE = "The transcriber's −5 ≤ x < −1 would need 2ⁿn in the denominator; the paper prints 2n, which gives −4 ≤ x < −2."


def solve(c=3.0, q=1.0):
    return (-c - 1, -c + 1, q > 0, q > 1)


def check(c=3.0, q=1.0):
    radius = 1 / root(lambda n: -math.log(2 * n ** q))
    left = abs(1 / (2 * 1e18 ** q)) < 1e-6
    right = by_growth(lambda x: 1 / (2 * x ** q)) == "converges"
    return (round(-c - radius, 4), round(-c + radius, 4), left, right)
