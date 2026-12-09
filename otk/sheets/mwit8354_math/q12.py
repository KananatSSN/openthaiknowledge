"""ข้อ 13 — A = (2⁴/(2²·5⁻²))·k − (−17)(2·5)⁻⁵/(2⁻⁷·5⁻⁷) + (10k)²/k = 100k + 1700 + 100k = 100(2k + 17): √A is whole when 2k + 17 is a
square, first at 25, so k = 4.

The answer is the least positive k. ``solve`` uses the simplified form; ``check`` evaluates the expression exactly for k = 1, 2, … .
"""

from fractions import Fraction
from math import isqrt

PARAMS = {"c": -17}
ANSWER = 4
VARIANTS = [{"c": -19}, {"c": 1}, {"c": -21}]
NOTE = "Some exponents are hard to read; the two 100k terms cancelling evenly supports the transcriber's reading."


def solve(c=-17):
    # A = 200k − 100c; need 2k − c a perfect square
    s = 1
    while True:
        k = s * s + c
        if k > 0 and k % 2 == 0:
            return k // 2
        s += 1


def check(c=-17):
    for k in range(1, 10 ** 5):
        A = (Fraction(2 ** 4) / (Fraction(2 ** 2) * Fraction(1, 5 ** 2))) * k \
            - Fraction(c) * Fraction(1, 10 ** 5) / (Fraction(1, 2 ** 7) * Fraction(1, 5 ** 7)) + Fraction((10 * k) ** 2, k)
        if A.denominator == 1 and A > 0 and isqrt(int(A)) ** 2 == A:
            return k
    return None
