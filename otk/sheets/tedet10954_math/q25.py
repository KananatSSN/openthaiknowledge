"""ข้อ 25 — A sings song 3 and D sings song 4.

``check`` tries all orders; n lists the songs refused by A, B, C and D."""
from itertools import permutations

PARAMS = {'n': [[1, 2, 4], [1, 3], [4], [1, 2]]}
ANSWER = 12
VARIANTS = [{'n': [[1, 2, 4], [1, 4], [3], [3, 4]]}]


def solve(n=[[1, 2, 4], [1, 3], [4], [1, 2]]):
    left = [[x for x in range(1, 5) if x not in r] for r in n]
    while any(len(x) > 1 for x in left):
        for k in range(4):
            if len(left[k]) == 1:
                left = [x if j == k else [y for y in x if y != left[k][0]] for j, x in enumerate(left)]
        for y in range(1, 5):
            have = [k for k in range(4) if y in left[k]]
            if len(have) == 1:
                left[have[0]] = [y]
    return left[0][0] * left[3][0]


def check(n=[[1, 2, 4], [1, 3], [4], [1, 2]]):
    fits = [p for p in permutations(range(1, 5)) if all(x not in r for x, r in zip(p, n))]
    return fits[0][0] * fits[0][3] if len(fits) == 1 else None

