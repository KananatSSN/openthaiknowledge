"""ข้อ 11 — |x − 3| ≤ |x + 1| gives x ≥ 1, and 3 must be left out of A.

``check`` compares B − A with the options on a grid."""
from fractions import Fraction as F

PARAMS = {'ask': True}
ANSWER = '3'
VARIANTS = [{'ask': False}]


def solve(ask=True):
    turn = F(3 - 1, 2)
    options = ((turn, None), (None, None), (turn, 3), (None, -1))
    return ', '.join(str(i) for i, o in enumerate(options, 1) if (o == (turn, 3)) == ask)


def check(ask=True):
    xs = [F(k, 4) for k in range(-80, 81)]
    left = {x for x in xs if x in (-1, 3) or not 1 / abs(x + 1) - 1 / abs(x - 3) <= 0}
    options = ({x for x in xs if x < 1}, {x for x in xs if x > -1}, {x for x in xs if x < 1 or x == 3},
               {x for x in xs if 1 < x < 20 or x == -1})
    return ', '.join(str(i) for i, o in enumerate(options, 1) if (o == left) == ask)
