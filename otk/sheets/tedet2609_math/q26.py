"""ข้อ 26 — A = 2, D = 4, B = 8, E = 6 and C = 10.

``check`` tries all orders; s lists the numbers."""
from itertools import permutations

PARAMS = {'s': (2, 4, 6, 8, 10)}
ANSWER = 12
VARIANTS = [{'s': (3, 6, 9, 12, 15)}]


def solve(s=(2, 4, 6, 8, 10)):
    a = next(v for v in s if 2 * v in s and 4 * v in s)
    e = next(v for v in s if v not in (a, 2 * a, 4 * a) and v + 2 * a in s)
    return a * e


def check(s=(2, 4, 6, 8, 10)):
    found = {a * e for a, b, c, d, e in permutations(s) if b == d + d and c == d + e and d == a + a}
    return found.pop() if len(found) == 1 else None

