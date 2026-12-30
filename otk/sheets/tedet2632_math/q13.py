"""ข้อ 13 — Figures 3, 4 and 5 fill the triangle without covering a part twice.

``check`` tries the triples as sums of powers of two; f lists the shaded parts, numbered clockwise from the upper right."""
from itertools import combinations

PARAMS = {'f': ((3, 6), (1, 4), (1, 5), (2, 3, 4), (6,))}
ANSWER = 12
VARIANTS = [{'f': ((3, 6), (1, 4), (2, 5), (2, 3, 4), (6,))}]


def solve(f=((3, 6), (1, 4), (1, 5), (2, 3, 4), (6,))):
    found = [sum(t) for t in combinations(range(1, 6), 3) if sorted(p for k in t for p in f[k - 1]) == [1, 2, 3, 4, 5, 6]]
    return found[0] if len(found) == 1 else None


def check(f=((3, 6), (1, 4), (1, 5), (2, 3, 4), (6,))):
    code = [sum(10 ** p for p in s) for s in f]
    found = {i + j + k + 3 for i in range(5) for j in range(i) for k in range(j) if code[i] + code[j] + code[k] == 1111110}
    return found.pop() if len(found) == 1 else None

