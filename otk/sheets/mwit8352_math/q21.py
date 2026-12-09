"""ข้อ 21 — houses A, B, C, D on a square with bridges AB, BC, CD, DA and AC: removing 2 of the 5 leaves 3 bridges, which must form a spanning
tree; the matrix-tree theorem gives 8.

The answer is the count. ``solve`` takes a cofactor of the Laplacian; ``check`` removes each pair and tests connectivity.
"""

from fractions import Fraction
from itertools import combinations

PARAMS = {"edges": (("A", "B"), ("B", "C"), ("C", "D"), ("D", "A"), ("A", "C")), "remove": 2}
ANSWER = 8
VARIANTS = [{"edges": (("A", "B"), ("B", "C"), ("C", "D"), ("D", "A"), ("A", "C"), ("B", "D")), "remove": 3},
            {"edges": (("A", "B"), ("B", "C"), ("C", "D"), ("D", "A")), "remove": 1},
            {"edges": (("A", "B"), ("B", "C"), ("C", "A"), ("C", "D")), "remove": 1}]


def _nodes(edges):
    return sorted({v for e in edges for v in e})


def solve(edges=(("A", "B"), ("B", "C"), ("C", "D"), ("D", "A"), ("A", "C")), remove=2):
    nodes = _nodes(edges)
    if len(edges) - remove != len(nodes) - 1:
        return None
    idx = {v: i for i, v in enumerate(nodes)}
    n = len(nodes)
    L = [[Fraction(0)] * n for _ in range(n)]
    for a, b in edges:
        i, j = idx[a], idx[b]
        L[i][i] += 1
        L[j][j] += 1
        L[i][j] -= 1
        L[j][i] -= 1
    M = [row[1:] for row in L[1:]]
    det, m = Fraction(1), len(M)
    for c in range(m):
        p = next((r for r in range(c, m) if M[r][c] != 0), None)
        if p is None:
            return 0
        if p != c:
            M[c], M[p] = M[p], M[c]
            det = -det
        det *= M[c][c]
        for r in range(c + 1, m):
            f = M[r][c] / M[c][c]
            M[r] = [x - f * y for x, y in zip(M[r], M[c])]
    return int(det)


def check(edges=(("A", "B"), ("B", "C"), ("C", "D"), ("D", "A"), ("A", "C")), remove=2):
    nodes = _nodes(edges)
    out = 0
    for gone in combinations(range(len(edges)), remove):
        keep = [e for i, e in enumerate(edges) if i not in gone]
        seen, stack = {nodes[0]}, [nodes[0]]
        while stack:
            v = stack.pop()
            for a, b in keep:
                for x, y in ((a, b), (b, a)):
                    if x == v and y not in seen:
                        seen.add(y)
                        stack.append(y)
        out += len(seen) == len(nodes)
    return out
