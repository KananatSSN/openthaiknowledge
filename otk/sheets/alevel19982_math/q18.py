"""ข้อ 18 — Rooms are shared out between the groups and the people counted as different: 43 ways.

The group of 6 and the group of 3 never share a room. ``check`` puts every guest in a room."""
from itertools import product
from math import comb

PARAMS = {'first': 6, 'second': 3, 'rooms': (2, 4, 6)}
ANSWER = 43
VARIANTS = [{'first': 5}, {'second': 2}, {'rooms': (3, 4, 5)}]


def solve(first=6, second=3, rooms=(2, 4, 6)):
    def ways(people, caps):                      # every room given to the group is used
        if not caps:
            return int(people == 0)
        return sum(comb(people, k) * ways(people - k, caps[1:])
                   for k in range(1, min(caps[0], people) + 1))
    total = 0
    for owner in product((0, 1, 2), repeat=len(rooms)):        # 0: left empty
        total += (ways(first, [c for c, o in zip(rooms, owner) if o == 1])
                  * ways(second, [c for c, o in zip(rooms, owner) if o == 2]))
    return total


def check(first=6, second=3, rooms=(2, 4, 6)):
    n = range(len(rooms))

    def seatings(people):
        return [s for s in product(n, repeat=people) if all(s.count(r) <= rooms[r] for r in n)]
    return sum(not set(a) & set(b) for a in seatings(first) for b in seatings(second))
