"""ข้อ 4 (digest 17) — Σ(1 − 2x)^{2n}/(n²·4ⁿ) (from n = 1; at n = 0 the term is undefined): with w = (1 − 2x)²/4 it is Σwⁿ/n², which
converges for |w| ≤ 1: |1 − 2x| ≤ 2, so −1/2 ≤ x ≤ 3/2, radius 1 about x = 1/2, both ends included.

The answer is (radius, left end, right end, left included?, right included?). ``check`` takes the radius in w from the root
test and tests the ends (w = 1: Σ1/n² by integral growth).
"""

import math

from otk.sheets.buu73240_math._verdict import by_growth
from otk.sheets.buu73246_math._conv import root

PARAMS = {"p": 2.0}
ANSWER = (1.0, -0.5, 1.5, True, True)
VARIANTS = [{"p": 1.0}, {"p": 0.5}, {"p": 3.0}]
TOL = 1e-6
NOTE = "The sum is printed from n = 0, where the term is undefined; taken from n = 1."


def solve(p=2.0):
    ends = p > 1
    return (1.0, -0.5, 1.5, ends, ends)


def check(p=2.0):
    rw = round(1 / root(lambda n: -p * math.log(n), 10 ** 12), 6)        # radius in w
    half = math.sqrt(4 * rw) / 2                                         # |1 − 2x| ≤ √(4w) ⇒ |x − 1/2| ≤ √(4w)/2
    ends = by_growth(lambda n: 1 / n ** p) == "converges"
    return (half, 0.5 - half, 0.5 + half, ends, ends)
