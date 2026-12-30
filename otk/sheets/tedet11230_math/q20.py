"""ข้อ 20 — Turning back 45° and 90° from west gives south-east. The answer is the option number.

``check`` walks in every direction; o lists the options."""
PARAMS = {'o': ('NW', 'NE', 'SE', 'S', 'SW')}
ANSWER = 3
VARIANTS = [{'o': ('SE', 'NE', 'NW', 'S', 'SW')}]


def solve(o=('NW', 'NE', 'SE', 'S', 'SW')):
    ring = ('N', 'NE', 'E', 'SE', 'S', 'SW', 'W', 'NW')
    return o.index(ring[ring.index('W') - 3]) + 1


def check(o=('NW', 'NE', 'SE', 'S', 'SW')):
    angle = {'N': 90, 'NE': 45, 'E': 0, 'SE': -45, 'S': -90, 'SW': -135, 'W': 180, 'NW': 135}
    return next(k for k, w in enumerate(o, 1) if (angle[w] - 90 - 45 - angle['W']) % 360 == 0)

