"""ข้อ 20 — 5 of the 6 glasses (5/6 of the bottle) go into 4 new glasses: each is 5/24 = 20.83…% of the bottle.

The answer is the percentage. ``check`` pours a bottle of 2400 units."""

from fractions import Fraction

PARAMS = {'g1': 6, 'drunk': 1, 'g2': 4}
ANSWER = 125 / 6
VARIANTS = [{'g2': 5}, {'drunk': 2}, {'g1': 8}]
TOL = 1e-9


def solve(g1=6, drunk=1, g2=4):
    return float(Fraction(100 * (g1 - drunk), g1 * g2))


def check(g1=6, drunk=1, g2=4):
    bottle = 2400
    left = bottle - drunk * bottle / g1
    return 100 * (left / g2) / bottle
