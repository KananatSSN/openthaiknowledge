"""ข้อ 18 — Pond C 8, Kong D 9, Gam E 14, Ploy A 15 and Wan B 10. The answer is the option number.

``check`` builds the round from Pond; o lists seat, name and age."""
from itertools import permutations

PARAMS = {'o': [('A', 'Ploy', 10), ('B', 'Wan', 15), ('C', 'Pond', 9), ('D', 'Kong', 8), ('E', 'Gam', 14)]}
ANSWER = 5
VARIANTS = [{'o': [('B', 'Wan', 15), ('C', 'Pond', 9), ('D', 'Kong', 8), ('E', 'Gam', 14), ('A', 'Ploy', 10)]}]


def solve(o=[('A', 'Ploy', 10), ('B', 'Wan', 15), ('C', 'Pond', 9), ('D', 'Kong', 8), ('E', 'Gam', 14)]):
    found = []
    # the neighbour on the right: C, D, E, A, B and round again
    for seats in permutations(('Ploy', 'Gam', 'Wan', 'Kong')):
        seats = ('Pond', *seats)
        at = {name: k for k, name in enumerate(seats)}
        if (at['Gam'] + 2) % 5 != at['Wan']:
            continue
        for pond in range(1, 14):
            for wan in range(pond + 1, 15):
                age = {'Ploy': 15, 'Pond': pond, 'Wan': wan, 'Gam': wan + 4}
                for kong in range(pond + 1, 15):
                    age['Kong'] = kong
                    ok = len(set(age.values())) == 5 and max(age.values()) == 15 and age[seats[1]] == pond + 1
                    if ok and age[seats[at['Ploy'] - 1]] == 14 and abs(wan - age[seats[(at['Wan'] + 1) % 5]]) == 2:
                        found.append({('CDEAB'[k], name, age[name]) for k, name in enumerate(seats)})
    assert len(found) == 1
    return next(k for k, x in enumerate(o, 1) if tuple(x) in found[0])


def check(o=[('A', 'Ploy', 10), ('B', 'Wan', 15), ('C', 'Pond', 9), ('D', 'Kong', 8), ('E', 'Gam', 14)]):
    # Gam sits two places before Wan; Gam is at most 14, so Gam is the one left of Ploy or Kong is
    good = set()
    for g in range(1, 5):
        w = (g + 2) % 5
        if w == 0:
            continue
        for p in {1, 2, 3, 4} - {g, w}:
            k = 10 - g - w - p
            for gam in range(6, 15):
                wan = gam - 4
                for kong in range(2, 15):
                    seat = {g: gam, w: wan, p: 15, k: kong}
                    pond = seat[1] - 1
                    seat[0] = pond
                    if pond > 0 and pond == min(seat.values()) and len({*seat.values()}) == 5 and seat[p - 1] == 14 and abs(wan - seat[(w + 1) % 5]) == 2:
                        good |= {('CDEAB'[s], n, seat[s]) for s, n in ((0, 'Pond'), (g, 'Gam'), (w, 'Wan'), (p, 'Ploy'), (k, 'Kong'))}
    assert len(good) == 5
    return [tuple(x) in good for x in o].index(True) + 1

