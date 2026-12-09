"""ข้อ 1 — sugar : milk = 3 : 4, milk : wheat = x : 12, wheat : sugar = 5 : 16: milk/wheat = (milk/sugar)(sugar/wheat) = (4/3)(16/5) = 64/15,
so x = 12·64/15 = 256/5.

The answer is x. ``check`` fixes sugar = 48 and builds the other amounts.
"""

from fractions import Fraction

PARAMS = {"sm": (3, 4), "w": 12, "ws": (5, 16)}
ANSWER = 256 / 5
VARIANTS = [{"w": 15}, {"sm": (1, 2)}, {"ws": (3, 4), "w": 9}]
TOL = 1e-12


def solve(sm=(3, 4), w=12, ws=(5, 16)):
    return float(w * Fraction(sm[1], sm[0]) * Fraction(ws[1], ws[0]))


def check(sm=(3, 4), w=12, ws=(5, 16)):
    sugar = Fraction(sm[0] * ws[1])
    milk = sugar * Fraction(sm[1], sm[0])
    wheat = sugar * Fraction(ws[0], ws[1])
    return float(milk / wheat * w)
