"""ข้อ 15 — E in 3, A in 4, D in 5 and B in 2.

``check`` checks the sentences on a list of streets; h is the place of the hospital on the left, from the north."""
from itertools import permutations

PARAMS = {'h': 0}
ANSWER = 4
VARIANTS = [{'h': 2}]


def solve(h=0):
    left = [1, 2]
    left.insert(h, None)
    spot = {n: (0, k) for k, n in enumerate(left) if n} | {3: (1, 0), 4: (1, 1), 5: (1, 2)}
    good = set()
    for a, b, c, d, e in permutations(range(1, 6)):
        (s, i), (t, j), (u, k), (v, m) = spot[a], spot[b], spot[d], spot[e]
        if s != t and t != u and j == k and s == v and i == m + 1:
            good.add(a)
    assert len(good) == 1
    return good.pop()


def check(h=0):
    # A lives on the side of D, so this side has three houses: the right one
    left = [1, 2]
    left.insert(h, 0)
    right = [3, 4, 5]
    good = []
    for k in range(3):
        if left[k]:
            for south, north in ((1, 0), (2, 1)):
                if k not in (south, north):
                    good.append(right[south])
    return good[0] if len(set(good)) == 1 else None

