"""ข้อ 18 — Ten routes, of which some go back on the right road and use the one-way street.

``check`` lists the routes from their corners; one is the direction of the one-way street."""
from itertools import permutations

PARAMS = {'one': 'RM'}
ANSWER = 10
VARIANTS = [{'one': 'MR'}]


def solve(one='RM'):
    # corners: L left road, T top, M and N on the middle road, S bottom, R right road
    roads = ['AL', 'LT', 'TB', 'TM', 'MN', 'NS', 'SA', 'LN', 'SR', 'RB', one]

    def go(p, used):
        if p == 'B':
            return 1
        n = 0
        for i, r in enumerate(roads):
            if i not in used and p in r and (r != one or p == one[0]):
                n += go(r.replace(p, ''), used | {i})
        return n
    return go('A', frozenset())


def check(one='RM'):
    near = {'A': 'LS', 'L': 'ATN', 'T': 'LBM', 'M': 'TN', 'N': 'MSL', 'S': 'NAR', 'R': 'SB'}
    near[one[0]] += one[1]
    n = 0
    for k in range(7):
        for mid in permutations('LTMNSR', k):
            way = 'A' + ''.join(mid) + 'B'
            n += all(b in near[a] for a, b in zip(way, way[1:]))
    return n                                 # no route can pass a corner twice: only three roads meet there

