"""ข้อ 26 — Floor 10 alone takes 41 s, floors 9 and 8 together 42 s; the other two lifts are faster.

``check`` chooses the top floors of the lifts and counts the stops they have time for; t is the time for the doors."""
from itertools import combinations

PARAMS = {'t': 5}
ANSWER = 42
VARIANTS = [{'t': 4}]


def solve(t=5):
    time = lambda s: 2 * 2 * (max(s) - 1) + t * len(s)


    def share(floors, lifts):
        # give the floors from the top down to one of the lifts
        if not floors:
            return max(time(s) for s in lifts if s)
        f, best = floors[0], 10 ** 6
        for i in range(4):
            if i == 0 or lifts[i - 1]:
                best = min(best, share(floors[1:], [s + [f] if j == i else s for j, s in enumerate(lifts)]))
            if not lifts[i]:
                break
        return best


    return share(list(range(10, 1, -1)), [[], [], [], []])


def check(t=5):
    for m in range(1, 200):
        for others in combinations(range(2, 10), 3):
            tops = (10, *others)
            room = {f: (m - 4 * (f - 1)) // t for f in tops}
            # the floors from f up must fit into the lifts that go that high
            if min(room.values()) > 0 and all(sum(room[k] for k in tops if k >= f) >= 11 - f for f in range(2, 11)):
                return m

