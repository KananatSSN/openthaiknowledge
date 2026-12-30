"""ข้อ 18 — Every face has the sum 18; 144 fillings fall into 144 ÷ 48 = 3 kinds.

``check`` fixes the smallest number in a corner and looks at its neighbours; v lists the numbers."""
from itertools import permutations

PARAMS = {'v': (1, 2, 3, 4, 5, 6, 7, 8)}
ANSWER = 3
VARIANTS = [{'v': (1, 2, 3, 4, 5, 6, 7, 9)}]


def solve(v=(1, 2, 3, 4, 5, 6, 7, 8)):
    half, good = sum(v) / 2, 0
    for p in permutations(v):                # corner k has the coordinates given by its binary digits
        if p[0] + p[1] + p[2] + p[3] == half and p[0] + p[1] + p[4] + p[5] == half and p[0] + p[2] + p[4] + p[6] == half:
            good += 1
    return good // (24 * 2)


def check(v=(1, 2, 3, 4, 5, 6, 7, 8)):
    half, kinds = sum(v) / 2, set()
    rest = set(v[1:])
    for a, b, c in permutations(rest, 3):    # a, b, c are joined to the smallest number
        x, y, z = half - v[0] - a - b, half - v[0] - a - c, half - v[0] - b - c
        if a < b < c and {a, b, c, x, y, z} < rest and len({a, b, c, x, y, z}) == 6:
            last = (rest - {a, b, c, x, y, z}).pop()
            if last + x + y + a == half and last + x + z + b == half and last + y + z + c == half:
                kinds.add((a, b, c))
    return len(kinds)

