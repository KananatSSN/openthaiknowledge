"""ข้อ 1.4 — x = 1 − 1/111111, y = 1 − 1/111111.5, z = 1 − 1/111111.33…: the smallest gap belongs to y, so y > z > x (option 3).

The answer is the option. ``fr`` lists the three fractions. ``solve`` compares the gaps 1 − value; ``check`` compares the fractions
by cross-multiplying."""

from fractions import Fraction

PARAMS = {'fr': ((111110, 111111), (222221, 222223), (333331, 333334))}
ANSWER = 3
VARIANTS = [{'fr': ((111110, 111111), (333331, 333334), (222221, 222223))}, {'fr': ((222221, 222223), (111110, 111111), (333331, 333334))}, {'fr': ((333331, 333334), (222221, 222223), (111110, 111111))}]


def solve(fr=((111110, 111111), (222221, 222223), (333331, 333334))):
    gaps = [Fraction(d - n, d) for n, d in fr]
    order = sorted(range(3), key=lambda i: gaps[i])          # biggest value first
    opts = [(0, 1, 2), (2, 0, 1), (1, 2, 0), (0, 2, 1)]
    return opts.index(tuple(order)) + 1 if tuple(order) in opts else None


def check(fr=((111110, 111111), (222221, 222223), (333331, 333334))):
    from functools import cmp_to_key
    cmp = lambda i, j: (fr[j][0] * fr[i][1] > fr[i][0] * fr[j][1]) - (fr[j][0] * fr[i][1] < fr[i][0] * fr[j][1])
    order = sorted(range(3), key=cmp_to_key(cmp))
    opts = [(0, 1, 2), (2, 0, 1), (1, 2, 0), (0, 2, 1)]
    return opts.index(tuple(order)) + 1 if tuple(order) in opts else None
