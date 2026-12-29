"""ข้อ 10 — |x − 4| ≤ 2x gives x ≥ 4/3, so A − B = (10, ∞); the others miss an end or a sign.

``check`` compares the sets on a fine grid."""
from fractions import Fraction as F

PARAMS = {'ask': True}
ANSWER = '3'
VARIANTS = [{'ask': False}]


def solve(ask=True):
    low = F(4, 3)
    right = (('[', -10, None), ('[', low, 10, ']'), ('(', 10, None), ('[', -10, low, ')'))
    said = (('(', -10, None), ('(', low, 10, ')'), ('(', 10, None), ('(', -low, 10, ')'))
    return ', '.join(str(i) for i, (r, s) in enumerate(zip(right, said), 1) if (r == s) == ask)


def check(ask=True):
    xs = [F(k, 3) for k in range(-60, 91)]
    A, B = {x for x in xs if abs(x - 4) <= 2 * x}, {x for x in xs if -10 <= x <= 10}
    said = ({x for x in xs if x > -10}, {x for x in xs if F(4, 3) < x < 10}, {x for x in xs if x > 10},
            {x for x in xs if F(-4, 3) < x < 10})
    return ', '.join(str(i) for i, (r, s) in enumerate(zip((A | B, A & B, A - B, B - A), said), 1) if (r == s) == ask)
