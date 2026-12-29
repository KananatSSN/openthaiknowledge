"""ข้อ 15 — ก every x but ±3 will do; ข x² = (9y + 4)/(y + 1) ≥ 0 lets y = −4/9 in as well.

``check`` tries x = 0 and the ends of the claimed range."""
from fractions import Fraction as F

PARAMS = {'domain': 'outside', 'end': 'open'}
ANSWER = 'ไม่มี'
VARIANTS = [{'domain': 'not 3'}, {'end': 'closed'}]


def _label(*truth):
    return ', '.join(n for n, t in zip('กข', truth) if t) or 'ไม่มี'


def solve(domain='outside', end='open'):
    return _label(domain == 'not 3', end == 'closed')


def check(domain='outside', end='open'):
    xs = [F(k, 4) for k in range(-80, 81)]
    has = {x for x in xs if 9 - x * x != 0}
    said = {x for x in xs if (abs(x) > 3 if domain == 'outside' else abs(x) != 3)}
    ys = [F(k, 9) for k in range(-90, 91)]
    reach = {y for y in ys if y != -1 and (9 * y + 4) / (y + 1) >= 0}
    claim = {y for y in ys if y < -1 or y > F(-4, 9) or (end == 'closed' and y == F(-4, 9))}
    return _label(has == said, reach == claim)
