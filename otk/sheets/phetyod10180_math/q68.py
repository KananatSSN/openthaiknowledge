"""ข้อ 68 — With t = eˣ = 2: t[0 − (t⁴ − 1) + (t³ − 1/t)] = 2(−15 + 7.5) = −15.

``check`` expands the determinant along the first column."""
from math import exp, log

PARAMS = {'t': 2}
ANSWER = -15
VARIANTS = [{'t': 3}]


def solve(t=2):
    return t * (-(t ** 4 - 1) + t ** 3 - 1 / t)


def check(t=2):
    x = log(t)
    (a, b, c), (d, e, f), (g, h, i) = [[exp(k * x) for k in row] for row in ((1, 1, 1), (-3, 4, 5), (-5, 6, 7))]
    return a * (e * i - f * h) - d * (b * i - c * h) + g * (b * f - c * e)
