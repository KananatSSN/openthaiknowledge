"""ข้อ 18 — Adam 5, Carol 4, Eric 3, Davis 1.

``check`` tries all orders; b is Betty's seat, a the seat of Adam in front of it and w the person asked for."""
from itertools import permutations

PARAMS = {'b': 2, 'a': 5, 'w': 'D'}
ANSWER = 1
VARIANTS = [{'w': 'E'}]


def solve(b=2, a=5, w='D'):
    seats = {1, 2, 3, 4, 5} - {b, a}
    found = set()
    for carol, davis, eric in permutations(seats):
        near = {1: {2}, 2: {1, 3}, 3: {2}, 4: {5}, 5: {4}}[carol]
        if not near & {b, davis} and eric < 4 and eric != carol - 3:
            found.add({'C': carol, 'D': davis, 'E': eric}[w])
    return found.pop() if len(found) == 1 else None


def check(b=2, a=5, w='D'):
    place = {1: (0, 0), 2: (1, 0), 3: (2, 0), 4: (0, 1), 5: (1, 1)}
    fit = []
    for who in permutations('ABCDE'):
        at = {x: place[k] for k, x in enumerate(who, 1)}
        beside = lambda x, y: at[x][1] == at[y][1] and abs(at[x][0] - at[y][0]) == 1
        if who[b - 1] == 'B' and who[a - 1] == 'A' and not beside('C', 'B') and not beside('C', 'D') and at['E'][1] == 0 and at['C'] != (at['E'][0], 1):
            fit.append(who.index(w) + 1)
    return fit[0] if len(fit) == 1 else None

