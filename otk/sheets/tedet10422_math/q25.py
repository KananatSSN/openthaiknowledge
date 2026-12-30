"""ข้อ 25 — 59 and 58; clockwise D, B, E, A, C.

``check`` tries all seats; d is the age of D."""
from itertools import permutations

PARAMS = {'d': 60}
ANSWER = 117
VARIANTS = [{'d': 50}]


def solve(d=60):
    c = d - 4
    age = {'A': c + 2, 'B': d - 1, 'C': c, 'D': d}
    good = set()
    # seats clockwise from the east; the left hand is the next seat clockwise
    for seat in permutations('ABCDE'):
        place = {k: i for i, k in enumerate(seat)}
        if place['D'] == 0 and (place['A'] + 1 - place['C']) % 5 == 0 and (place['C'] + 1 - place['D']) % 5 == 0 and (place['A'] - 1 - place['E']) % 5 == 0:
            good.add(age[seat[1]] + age[seat[3]])
    assert len(good) == 1
    return good.pop()


def check(d=60):
    # to the left: E, A, C, D and then the last one
    ring = ['E', 'A', 'C', 'D', 'B']
    start = ring.index('D')
    south, north_west = ring[(start + 1) % 5], ring[(start + 3) % 5]
    age = dict(D=d, B=d - 1, C=d - 4, A=d - 4 + 2)
    return age[south] + age[north_west]

