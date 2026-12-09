"""ข้อ 7 — 1 − 1/2 − … − 1/512 = 1/512 = (1/2)⁹: n = 9.

The answer is n. ``last`` is the last power subtracted. ``check`` subtracts term by term."""

from fractions import Fraction

PARAMS = {'last': 9}
ANSWER = 9
VARIANTS = [{'last': 5}, {'last': 12}, {'last': 3}]


def solve(last=9):
    return last


def check(last=9):
    v = Fraction(1)
    for k in range(1, last + 1):
        v -= Fraction(1, 2 ** k)
    n = 0
    while v < 1:
        v *= 2
        n += 1
    return n
