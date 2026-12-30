"""ข้อ 26 — 2-12-16, 4-8-18, 4-12-14 and 6-8-16.

``check`` takes the three on a line away; s is the sum."""
from itertools import combinations

PARAMS = {'s': 30}
ANSWER = 4
VARIANTS = [{'s': 28}]


def solve(s=30):
    place = {2 * (3 * r + c + 1): (r, c) for r in range(3) for c in range(3)}
    count = 0
    for t in combinations(place, 3):
        (a, b), (c, d), (e, f) = (place[x] for x in t)
        count += sum(t) == s and (c - a) * (f - b) != (d - b) * (e - a)
    return count


def check(s=30):
    lines = [{2, 4, 6}, {8, 10, 12}, {14, 16, 18}, {2, 8, 14}, {4, 10, 16}, {6, 12, 18}, {2, 10, 18}, {6, 10, 14}]
    return sum(a < b < c and {a, b, c} not in lines for a in range(2, 19, 2) for b in range(2, 19, 2) for c in [s - a - b] if c in range(2, 19, 2))

