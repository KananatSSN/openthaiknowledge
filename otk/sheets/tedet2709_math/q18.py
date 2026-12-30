"""ข้อ 18 — Each line has 44, so B + C = 33, D + E = 36 and A = 85 − 69.

``check`` works with the sum of the lines; t lists the tips clockwise from the top."""
from itertools import permutations

PARAMS = {'t': (2, 4, 6, 8, 5)}
ANSWER = 16
VARIANTS = [{'t': (2, 5, 8, 6, 4)}]


def solve(t=(2, 4, 6, 8, 5)):
    found = set()
    for a, b, c, d, e in permutations(range(15, 20)):
        if len({t[0] + a + b + t[3], t[0] + e + d + t[2], t[4] + a + e + t[1], t[4] + b + c + t[2], t[1] + d + c + t[3]}) == 1:
            found.add(a)
    return found.pop() if len(found) == 1 else None


def check(t=(2, 4, 6, 8, 5)):
    inside = sum(range(15, 20))
    line = 2 * (inside + sum(t)) // 5
    bc, de = line - t[4] - t[2], line - t[0] - t[2]
    return inside - bc - de

