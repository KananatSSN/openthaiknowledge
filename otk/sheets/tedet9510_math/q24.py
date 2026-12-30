"""ข้อ 24 — Only 1, 3 and 6 fit.

``check`` goes through the cases for the first marble; c and d list the pairs of marbles on the scales."""
from itertools import product

PARAMS = {'c': (1, 4, 3, 5), 'd': (1, 6, 3, 5)}
ANSWER = 136
VARIANTS = [{'c': (2, 4, 3, 5), 'd': (2, 6, 3, 5)}]


def solve(c=(1, 4, 3, 5), d=(1, 6, 3, 5)):
    good = []
    for heavy in product((1, 2), (3, 4), (5, 6)):
        w = [k in heavy for k in range(7)]
        if w[c[0]] + w[c[1]] == w[c[2]] + w[c[3]] and w[d[0]] + w[d[1]] > w[d[2]] + w[d[3]]:
            good.append(''.join(map(str, heavy)))
    assert len(good) == 1
    return int(good[0])


def check(c=(1, 4, 3, 5), d=(1, 6, 3, 5)):
    found = []
    for n in range(64):
        w = {k: 2 + (n >> (k - 1) & 1) for k in range(1, 7)}
        if w[1] == w[2] or w[3] == w[4] or w[5] == w[6]:
            continue
        if w[c[0]] - w[c[2]] == w[c[3]] - w[c[1]] and w[d[0]] - w[d[2]] > w[d[3]] - w[d[1]]:
            found.append(int(''.join(str(k) for k in w if w[k] == 3)))
    return found[0] if len(found) == 1 else None

