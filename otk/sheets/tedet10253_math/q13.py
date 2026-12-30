"""ข้อ 13 — 7, 6 and 3 of 16 parts. The answer is the option number.

``check`` measures points on a fine grid; o lists the options with n net, s stripes, d dots."""
from itertools import product

PARAMS = {'o': ['sdn', 'snd', 'nsd', 'nds', 'dsn']}
ANSWER = 3
VARIANTS = [{'o': ['snd', 'nsd', 'nds', 'dsn', 'sdn']}]


def solve(o=['sdn', 'snd', 'nsd', 'nds', 'dsn']):
    area = {'n': 2 + 2 + (4 - 1), 's': (4 - 1) + 2 + 1, 'd': 2 + 1}
    assert sum(area.values()) == 16
    return o.index(''.join(sorted(area, key=area.get, reverse=True))) + 1


def check(o=['sdn', 'snd', 'nsd', 'nds', 'dsn']):
    count = dict.fromkeys('nsd', 0)
    for i, j in product(range(100), repeat=2):
        # the square has the side 4, y goes down
        x, y = (4 * i + 2) / 100, (4 * j + 1) / 100
        if x < 2 and y < 2:
            kind = 'd' if y > x else 'n'
        elif y < 2:
            kind = 'd' if y > 1 and max(x - 3, 3 - x) < 2 - y else 's'
        elif x < 2:
            kind = 's' if x < 1 else 'n'
        else:
            kind = 's' if x - 2 < 1 - max(y - 3, 3 - y) else 'n'
        count[kind] += 1
    return next(k for k, t in enumerate(o, 1) if count[t[0]] > count[t[1]] > count[t[2]])

