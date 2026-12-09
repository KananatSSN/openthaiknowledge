"""ข้อ 19 — dice cut from two calendar sheets, faces 9, 13, 14, 15, 16, 20 and 13, 17, 18, 19, 20, 27: a total above 33 in 16 of 36 throws, 4/9,
so a + b = 13.

The answer is a + b. ``solve`` counts, for each face of the first die, the faces of the second above 33 − face (by bisection); ``check``
lists all 36 throws.
"""

from bisect import bisect_right
from fractions import Fraction

PARAMS = {"d1": (9, 13, 14, 15, 16, 20), "d2": (13, 17, 18, 19, 20, 27), "t": 33}
ANSWER = 13
VARIANTS = [{"t": 30}, {"t": 40}, {"d1": (9, 13, 14, 15, 16, 12)}]
NOTE = "The recollector is unsure of the first die's face 20; it matches its place under 13 on the calendar."


def solve(d1=(9, 13, 14, 15, 16, 20), d2=(13, 17, 18, 19, 20, 27), t=33):
    s = sorted(d2)
    hits = sum(len(s) - bisect_right(s, t - a) for a in d1)
    p = Fraction(hits, len(d1) * len(d2))
    return p.numerator + p.denominator


def check(d1=(9, 13, 14, 15, 16, 20), d2=(13, 17, 18, 19, 20, 27), t=33):
    p = Fraction(sum(1 for a in d1 for b in d2 if a + b > t), 36)
    return p.numerator + p.denominator
