"""ข้อ 35 — Σx² = 1150 and Σ(x − 5)² = 1150 − 10Σx + 250 = 500 give Σx = 90 (mean 9) and variance 115 − 81 = 34; 2x + 5 has variance
4 × 34 = 136.

The answer is the new variance. ``check`` builds a data set with those moments."""

from fractions import Fraction

PARAMS = {'n': 10, 'msq': 115, 'c': 5, 'ssd': 500, 'scale': 2}
ANSWER = 136
VARIANTS = [{'ssd': 400}, {'scale': 3}, {'c': 4, 'ssd': 470}]
TOL = 1e-6
NOTE = 'The data set is any one with the given moments; the variance depends only on them (n is even).'


def solve(n=10, msq=115, c=5, ssd=500, scale=2):
    sx2 = n * msq
    sx = Fraction(sx2 + n * c * c - ssd, 2 * c)
    var = Fraction(sx2, n) - (sx / n) ** 2
    v = scale * scale * var
    return int(v) if v.denominator == 1 else float(v)


def check(n=10, msq=115, c=5, ssd=500, scale=2):
    import math
    sx2 = n * msq
    sx = (sx2 + n * c * c - ssd) / (2 * c)
    mu = sx / n
    sd = math.sqrt(msq - mu * mu)
    xs = [mu + sd * (1 if i % 2 else -1) for i in range(n)]
    ys = [scale * x + 5 for x in xs]
    m = sum(ys) / n
    v = sum((y - m) ** 2 for y in ys) / n
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v
