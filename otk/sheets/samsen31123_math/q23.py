"""ข้อ 23 — 1 day 5 h 36 min is 29.6 hours; 2.22/29.6 = 3/40 cm³ an hour.

The answer is the rate. ``check`` works in minutes."""

from fractions import Fraction

PARAMS = {'vol': (222, 100), 't': (1, 5, 36)}
ANSWER = 3 / 40
VARIANTS = [{'t': (0, 7, 24)}, {'vol': (111, 100)}, {'t': (2, 0, 0)}]
TOL = 1e-12


def solve(vol=(222, 100), t=(1, 5, 36)):
    h = t[0] * 24 + t[1] + Fraction(t[2], 60)
    return float(Fraction(*vol) / h)


def check(vol=(222, 100), t=(1, 5, 36)):
    m = (t[0] * 24 + t[1]) * 60 + t[2]
    return vol[0] / vol[1] / m * 60
