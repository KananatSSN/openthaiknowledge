"""ข้อ 6 — the gaps from 1 are 1/1111111, 1/2222222, 1/1000000 and 1/10000000: 0.9999999 is largest (option 4).

The answer is the option. ``check`` compares the numbers as exact fractions."""

from fractions import Fraction

PARAMS = {'opts': ((1111110, 1111111), (2222221, 2222222), (999999, 1000000), (9999999, 10000000))}
ANSWER = 4
VARIANTS = [{'opts': ((1111110, 1111111), (9999999, 10000000), (999999, 1000000))}, {'opts': ((2222221, 2222222), (999999, 1000000))}, {'opts': ((999999, 1000000), (1111110, 1111111))}]


def solve(opts=((1111110, 1111111), (2222221, 2222222), (999999, 1000000), (9999999, 10000000))):
    gaps = [Fraction(b - a, b) for a, b in opts]
    return gaps.index(min(gaps)) + 1


def check(opts=((1111110, 1111111), (2222221, 2222222), (999999, 1000000), (9999999, 10000000))):
    vals = [Fraction(a, b) for a, b in opts]
    return vals.index(max(vals)) + 1
