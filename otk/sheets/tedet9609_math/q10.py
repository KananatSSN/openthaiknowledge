"""ข้อ 10 — One at the right angle, three at the middle of the long side and two at the middle of each short side.

``check`` adds up fold by fold; f is the number of folds."""
from itertools import combinations

PARAMS = {'f': 2}
ANSWER = 8
VARIANTS = [{'f': 1}]


def solve(f=2):
    # corners at (0, 0), (4, 0) and (0, 4); lines from each point
    lines = [((0, 0), (4, 0)), ((0, 0), (0, 4)), ((4, 0), (0, 4)), ((0, 0), (2, 2))]
    if f == 2:
        lines += [((2, 2), (2, 0)), ((2, 2), (0, 2))]
    rays = {}
    for (a, b), (c, d) in lines:
        n = max(abs(c - a), abs(d - b))
        step = ((c - a) // n, (d - b) // n)
        for k in range(n + 1):
            spot = rays.setdefault((a + k * step[0], b + k * step[1]), set())
            if k < n:
                spot.add(step)
            if k:
                spot.add((-step[0], -step[1]))
    return sum(a * c + b * d == 0 for spot in rays.values() for (a, b), (c, d) in combinations(sorted(spot), 2))


def check(f=2):
    count = 1 + 2
    if f == 2:
        # the new folds meet at a right angle and stand on the short sides
        count += 1 + 2 + 2
    return count

