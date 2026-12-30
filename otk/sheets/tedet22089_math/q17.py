"""ข้อ 17 — A = 1, D = 3, C = 4, B = 2 and E = 5.

``check`` argues with the sums; s and t are the values of ♦ and ▲."""
from itertools import permutations

PARAMS = {'s': 4, 't': 7}
ANSWER = 6
VARIANTS = [{'s': 5, 't': 6}]


def solve(s=4, t=7):
    found = {b + c for a, b, c, d, e in permutations(range(1, 6)) if a + b + c == 7 and a + d == s and b + e == t}
    return found.pop() if len(found) == 1 else None


def check(s=4, t=7):
    # A + B + C = 7 forces 1, 2, 4; so D and E are 3 and 5
    found = set()
    for d, e in ((3, 5), (5, 3)):
        a, b = s - d, t - e
        if {a, b} < {1, 2, 4} and a != b:
            found.add(7 - a)
    return found.pop() if len(found) == 1 else None

