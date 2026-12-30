"""ข้อ 19 — Opposite faces: 2 and 9, 4 and 6, 3 and 8.

``check`` tries all dice; s is the sum at the back."""
from itertools import permutations

PARAMS = {'s': 34}
ANSWER = 9
VARIANTS = [{'s': 38}]


def solve(s=34):
    back = {2: 9, 9: 2, 4: 6, 6: 4, 3: 8, 8: 3}
    left = s - sum(back[x] for x in (2, 4, 3, 8, 4))
    return back[left]


def check(s=34):
    views = {(6, 2, 8), (4, 2, 3), (4, 3, 9)}
    found = set()
    for top, front, right, low, back, left in permutations((2, 3, 4, 6, 8, 9)):
        # three faces around each corner, clockwise
        seen = set()
        for a, b, c in ((top, front, right), (top, right, back), (top, back, left), (top, left, front), (low, right, front), (low, back, right), (low, left, back), (low, front, left)):
            seen |= {(a, b, c), (b, c, a), (c, a, b)}
        if views <= seen:
            over = {top: low, low: top, front: back, back: front, left: right, right: left}
            found |= {x for x in over if over[x] + sum(over[y] for y in (2, 4, 3, 8, 4)) == s}
    return found.pop() if len(found) == 1 else None

