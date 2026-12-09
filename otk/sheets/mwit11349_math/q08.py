"""ข้อ 8 — (1 + 2 + … + n)/n = (n + 1)/2 for n = 1, 3, …, 63, i.e. 1, 2, …, 32: A = 32·33/2 = 528, 2A = 1056.

The answer is 2A. ``check`` adds the fractions in exact arithmetic.
"""

from fractions import Fraction

PARAMS = {"top": 63}
ANSWER = 1056
VARIANTS = [{"top": 1}, {"top": 9}, {"top": 99}]


def solve(top=63):
    m = (top + 1) // 2
    return m * (m + 1)


def check(top=63):
    A = sum(Fraction(k, n) for n in range(1, top + 1, 2) for k in range(1, n + 1))
    return int(2 * A)
