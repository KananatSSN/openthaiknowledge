"""ข้อ 28 — Outside 320 + 60 cm, inside 2 · (80 + 40) cm.

``check`` adds the parts of both ways; d is the diameter 20."""
from fractions import Fraction

PARAMS = {'d': 20}
ANSWER = 140
VARIANTS = [{'d': 10}]


def solve(d=20):
    return 3 * d + 4 * d                         # one full turn, and one diameter less on each side


def check(d=20):
    outer = inner = Fraction(0)
    for side in (100, 60, 100, 60):
        outer += side + Fraction(3 * d, 4)       # and a quarter turn around the corner
        inner += side - d
    return outer - inner

