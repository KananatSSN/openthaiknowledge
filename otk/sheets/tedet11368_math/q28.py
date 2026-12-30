"""ข้อ 28 — A fourth, B second, C third.

``check`` tries all orders; x lists the places that A, B and C do not have."""
from itertools import permutations

PARAMS = {'x': (2, 3, 4)}
ANSWER = 423
VARIANTS = [{'x': (4, 3, 2)}]


def solve(x=(2, 3, 4)):
    return max(100 * a + 10 * b + c for a, b, c in permutations((2, 3, 4)) if a != x[0] and b != x[1] and c != x[2])


def check(x=(2, 3, 4)):
    for n in range(432, 233, -1):
        d = [int(c) for c in str(n)]
        if sorted(d) == [2, 3, 4] and all(a != b for a, b in zip(d, x)):
            return n
    return None

