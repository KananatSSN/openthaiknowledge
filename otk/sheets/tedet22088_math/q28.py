"""ข้อ 28 — Five equal sums S give 5S = 45 + B + D + F + H, and S = 14 is the largest.

``check`` fills all places; k adds the same number to each of 1 to 9."""
from itertools import permutations

PARAMS = {'k': 0}
ANSWER = 25
VARIANTS = [{'k': 1}]


def solve(k=0):
    best = (0, 0)
    use = set(range(1 + k, 10 + k))
    for b, d, f, h in permutations(use, 4):
        total = sum(use) + b + d + f + h
        if total % 5 == 0:
            s = total // 5
            if {b, d, f, h, s - b, s - b - d, s - d - f, s - f - h, s - h} == use:
                best = max(best, (s, b + d + f + h))
    return best[1]


def check(k=0):
    best = {}
    for a, b, c, d, e in permutations(range(1 + k, 10 + k), 5):
        s = a + b
        if b + c + d != s:
            continue
        f = s - d - e
        rest = set(range(1 + k, 10 + k)) - {a, b, c, d, e}
        if f in rest:
            rest.remove(f)
            for g, h, i in permutations(rest):
                if f + g + h == s == h + i:
                    best[s] = b + d + f + h
    return best[max(best)]

