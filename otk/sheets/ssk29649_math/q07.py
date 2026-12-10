"""ข้อ 1.7 — the top is 0.0002 + 0.02 + 0.002 = 0.0222 and the bottom 0.008 + 0.08 + 0.0008 = 0.0888: 0.25.

The answer is the value. ``check`` uses floats."""

from fractions import Fraction

PARAMS = {'k': 1}
ANSWER = 0.25
VARIANTS = [{'k': 2}, {'k': 3}, {'k': 5}]
TOL = 1e-9
NOTE = 'The variants scale numerator and denominator alike, so the value stays 0.25.'


def solve(k=1):
    d = lambda s: Fraction(s) * k
    top = d("0.01") * d("0.02") / k + d("0.02") + d("0.1") * d("0.1") * d("0.2") / (k * k)
    bot = d("0.2") * d("0.2") * d("0.2") / (k * k) + d("0.08") + d("0.04") * d("0.02") / k
    return float(top / bot)


def check(k=1):
    top = 0.01 * 0.02 * k + 0.02 * k + 0.1 * 0.1 * 0.2 * k
    bot = 0.2 * 0.2 * 0.2 * k + 0.08 * k + 0.04 * 0.02 * k
    return top / bot
