"""ข้อ 2 — 64 of 145 squares.

``check`` counts the letters one by one; m is the length of the middle bar of E."""
from fractions import Fraction
from math import gcd

PARAMS = {'m': 4}
ANSWER = 785
VARIANTS = [{'m': 3}]


def solve(m=4):
    T, E, D = 5 + 4, 5 + 1 + m + 1 + 5, 4 + 2 * 3 + 4
    dark, whole = 2 * T + 2 * E + D, 5 * (5 * 5 + 4)
    g = gcd(dark, whole)
    return dark // g * 10 + whole // g


def check(m=4):
    bar = '#' * m + '.' * (5 - m)
    letters = {'T': ('#####',) + ('..#..',) * 4, 'E': ('#####', '#....', bar, '#....', '#####'), 'D': ('####.',) + ('#...#',) * 3 + ('####.',)}
    rows = ['.'.join(letters[x][r] for x in 'TEDET') for r in range(5)]
    x = Fraction(sum(r.count('#') for r in rows), sum(map(len, rows)))
    return 10 * x.numerator + x.denominator

