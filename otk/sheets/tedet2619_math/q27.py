"""ข้อ 27 — 94 − 65.

``check`` tries all numbers; t is the 94."""
from itertools import permutations

PARAMS = {'t': 94}
ANSWER = 29
VARIANTS = [{'t': 57}]


def solve(t=94):
    return min(abs(t - 10 * a - b) for a, b in permutations((4, 5, 6), 2))


def check(t=94):
    for gap in range(100):
        for v in (t - gap, t + gap):
            if set(str(v)) < set('456') and len(set(str(v))) == 2:
                return gap
    return None

