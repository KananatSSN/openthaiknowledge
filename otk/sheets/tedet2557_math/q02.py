"""ข้อ 2 — Two mirrors across and one down turn the picture upside down up to a mirror; the 45° line then turns up into right. The answer is the option number.

``check`` reflects three points of the picture; m lists the mirrors (V, H, D) and o the directions of the tip in the options."""
PARAMS = {'m': 'VHVD', 'o': ('up', 'right', 'slanted', 'down', 'left')}
ANSWER = 2
VARIANTS = [{'m': 'VVVD', 'o': ('up', 'right', 'slanted', 'down', 'left')}]


def solve(m='VHVD', o=('up', 'right', 'slanted', 'down', 'left')):
    up = m.count('H') % 2 == 0
    # the falling 45° line swaps up with left and down with right
    return o.index('left' if up else 'right') + 1


def check(m='VHVD', o=('up', 'right', 'slanted', 'down', 'left')):
    tip, face = (0, 2), (0, 0)
    for k in m:
        move = {'V': lambda p: (10 - p[0], p[1]), 'H': lambda p: (p[0], -6 - p[1]), 'D': lambda p: (-p[1], -p[0])}[k]
        tip, face = move(tip), move(face)
    way = (tip[0] - face[0], tip[1] - face[1])
    return o.index({(0, 2): 'up', (2, 0): 'right', (0, -2): 'down', (-2, 0): 'left'}[way]) + 1

