"""ข้อ 21 — D is yellow, E blue, B green and A purple. The answer is the option number.

``check`` tries all ways to give the colours; o lists the options."""
from itertools import permutations

PARAMS = {'o': ('black', 'yellow', 'green', 'purple', 'blue')}
ANSWER = 4
VARIANTS = [{'o': ('purple', 'yellow', 'green', 'black', 'blue')}]


def solve(o=('black', 'yellow', 'green', 'purple', 'blue')):
    at = {'black': (0, 0, 0)}
    x, y, z = at['black']
    at['yellow'] = (x + 1, y, z)
    x, y, z = at['yellow']
    at['blue'] = (x, y + 1, z)
    x, y, z = at['blue']
    at['green'] = (x, y, z + 1)
    x, y, z = at['green']
    at['purple'] = (x - 1, y, z)
    return next(o.index(c) + 1 for c, p in at.items() if p == (0, 1, 1))


def check(o=('black', 'yellow', 'green', 'purple', 'blue')):
    place = {'A': (0, 1, 1), 'B': (1, 1, 1), 'C': (-1, 1, 0), 'D': (1, 0, 0), 'E': (1, 1, 0)}
    found = set()
    for names in permutations('ABCDE', 4):
        at = dict(zip(('yellow', 'green', 'purple', 'blue'), (place[w] for w in names)))
        step = lambda p, r: tuple(a - b for a, b in zip(at[p], at[r]))
        if at['yellow'] == (1, 0, 0) and step('purple', 'green') == (-1, 0, 0) and step('green', 'blue') == (0, 0, 1) and step('blue', 'yellow') == (0, 1, 0):
            found |= {o.index(c) + 1 for c, p in at.items() if p == place['A']}
    return found.pop() if len(found) == 1 else None

