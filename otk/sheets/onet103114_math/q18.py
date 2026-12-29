"""ข้อ 18 — ข. plays ซอด้วง, and everyone who does also plays ซออู้: option 5. Club membership does not follow for either.

``plays`` is what ข. is given to play. The answer lists the conclusions that must follow.
``check`` lists every case that fits the premises."""
from itertools import product

PARAMS = {'plays': 'ซอด้วง'}
ANSWER = '5'
VARIANTS = [{'plays': 'ซออู้'}]


def solve(plays='ซอด้วง'):
    return '5' if plays == 'ซอด้วง' else 'ไม่มี'


def check(plays='ซอด้วง'):
    people = [(club, duang, u) for club, duang, u in product((True, False), repeat=3)
              if (u or not club) and (u or not duang)]
    left = {1, 2, 3, 4, 5}
    for a, b in product(people, repeat=2):
        if not a[2] or not (b[1] if plays == 'ซอด้วง' else b[2]):
            continue
        ends = (a[1], a[0], not b[0], b[0], b[1] and b[2])
        left -= {i for i, t in enumerate(ends, 1) if not t}
    return ', '.join(map(str, sorted(left))) or 'ไม่มี'
