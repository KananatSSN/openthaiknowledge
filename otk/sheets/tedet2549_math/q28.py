"""ข้อ 28 — Two days are 96 minutes or 24°, towards the east. The answer is the option number.

``check`` compares the turns of the sky; o lists the options as (side, degrees)."""
from fractions import Fraction

PARAMS = {'o': (('E', 4), ('E', 10), ('W', 10), ('E', 20), ('W', 20))}
ANSWER = 4
VARIANTS = [{'o': (('E', 20), ('E', 10), ('W', 10), ('E', 4), ('W', 20))}]


def solve(o=(('E', 4), ('E', 10), ('W', 10), ('E', 20), ('W', 20))):
    shift = Fraction(2 * 48 * 360, 24 * 60)
    near = min((d for s, d in o if s == 'E'), key=lambda d: abs(d - shift))
    return o.index(('E', near)) + 1


def check(o=(('E', 4), ('E', 10), ('W', 10), ('E', 20), ('W', 20))):
    # place of the moon in degrees west of its rising point after the same time
    minutes = 300
    before, after = minutes / 4, (minutes - 2 * 48) / 4
    east = before - after
    return min(range(5), key=lambda k: abs((1 if o[k][0] == 'E' else -1) * o[k][1] - east)) + 1

