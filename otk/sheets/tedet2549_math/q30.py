"""ข้อ 30 — G, E, B and A fill 5 + 10 + 20 + 25 = 60 MB.

``check`` installs by whole-number comparison; m is the 60 MB."""
from fractions import Fraction

PARAMS = {'m': 60}
ANSWER = 4
VARIANTS = [{'m': 40}]


def solve(m=60):
    size = {'A': (25, 14), 'B': (20, 12), 'C': (30, 8), 'D': (15, 3), 'E': (10, 10), 'F': (20, 5), 'G': (5, 6)}
    n = used = 0
    for k in sorted(size, key=lambda k: Fraction(-size[k][1], size[k][0])):
        used += size[k][0]
        if used > m:
            break
        n += 1
    return n


def check(m=60):
    left = [(25, 14), (20, 12), (30, 8), (15, 3), (10, 10), (20, 5), (5, 6)]
    free, n = m, 0
    while left:
        top = left[0]
        for t in left:
            if t[1] * top[0] > top[1] * t[0]:
                top = t
        if top[0] > free:
            return n
        free -= top[0]
        left.remove(top)
        n += 1
    return n
