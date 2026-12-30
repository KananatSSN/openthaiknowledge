"""ข้อ 14 — b_n = n(n + 1)(n + 2)/6 and the squares add up to n(n + 1)(2n + 1)/6: the limit of (n + 2)/(2n + 1) is 1/2.

``check`` adds up to large n and extrapolates; k is a factor on every a_n."""
from fractions import Fraction

PARAMS = {'k': 1}
ANSWER = 1 / 2
VARIANTS = [{'k': 3}]
TOL = 1e-6


def solve(k=1):
    return k / 6 / (1 / 3)


def check(k=1):
    values, a, b, squares = {}, 0, 0, 0
    for n in range(1, 4001):
        a += k * n
        b += a
        squares += n * n
        if n in (2000, 4000):
            values[n] = Fraction(b, squares)
    return float(2 * values[4000] - values[2000])
