"""ข้อ 10 — Three steps of 45°.

``check`` turns by degrees; d is the direction."""
import math

PARAMS = {'d': 'SE'}
ANSWER = 135
VARIANTS = [{'d': 'SW'}]


def solve(d='SE'):
    return 45 * ('N', 'NE', 'E', 'SE', 'S', 'SW', 'W', 'NW').index(d)


def check(d='SE'):
    way = {'N': (0, 1), 'E': (1, 0), 'S': (0, -1), 'W': (-1, 0)}
    x, y = (sum(way[c][i] for c in d) for i in (0, 1))
    return round(math.degrees(math.atan2(x, y))) % 360

