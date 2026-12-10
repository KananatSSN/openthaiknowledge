"""ข้อ 10 — stage n lists k/(n + 1 − k): stage 17 has 10/8 and 14/4 in places 10 and 14, adding to 19/4.

The answer is the sum. ``check`` writes out the stage."""

from fractions import Fraction

PARAMS = {'stage': 17, 'i': 10, 'j': 14}
ANSWER = 4.75
VARIANTS = [{'stage': 20}, {'i': 5}, {'stage': 12, 'i': 3, 'j': 9}]
TOL = 1e-12


def solve(stage=17, i=10, j=14):
    return float(Fraction(i, stage + 1 - i) + Fraction(j, stage + 1 - j))


def check(stage=17, i=10, j=14):
    row = [(k, stage + 1 - k) for k in range(1, stage + 1)]
    a, b = row[i - 1], row[j - 1]
    return a[0] / a[1] + b[0] / b[1]
