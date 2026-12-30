"""ข้อ 28 — BAC, BCF, DAF, DCG, ECG, EDF, FAE and FBE, the corner first.

``check`` uses Pythagoras; p lists the points."""
from itertools import combinations

PARAMS = {'p': {'A': (3, 2), 'B': (5, 2), 'C': (5, 1), 'D': (6, 5), 'E': (9, 5), 'F': (9, 2), 'G': (10, 4)}}
ANSWER = 8
VARIANTS = [{'p': {'A': (3, 2), 'B': (5, 2), 'C': (5, 1), 'D': (6, 5), 'E': (9, 5), 'F': (9, 2), 'G': (11, 4)}}]


def solve(p={'A': (3, 2), 'B': (5, 2), 'C': (5, 1), 'D': (6, 5), 'E': (9, 5), 'F': (9, 2), 'G': (10, 4)}):
    return sum((p[a][0] - p[v][0]) * (p[b][0] - p[v][0]) + (p[a][1] - p[v][1]) * (p[b][1] - p[v][1]) == 0 for v in p for a, b in combinations([k for k in p if k != v], 2))


def check(p={'A': (3, 2), 'B': (5, 2), 'C': (5, 1), 'D': (6, 5), 'E': (9, 5), 'F': (9, 2), 'G': (10, 4)}):
    far = lambda a, b: (a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2
    count = 0
    for a, b, c in combinations(p.values(), 3):
        x, y, z = sorted((far(a, b), far(b, c), far(a, c)))
        count += x + y == z
    return count

