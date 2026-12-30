"""ข้อ 6 — Two in the bowl, two where the handle starts and two in the handle.

``check`` measures the angles; s lists the stars."""
from itertools import combinations
from math import atan2, degrees

PARAMS = {'s': [(153, 108), (307, 82), (343, 162), (149, 214), (445, 179), (527, 210), (649, 163)]}
ANSWER = 6
VARIANTS = [{'s': [(153, 108), (307, 82), (343, 162), (149, 214), (445, 179), (527, 210)]}]


def solve(s=[(153, 108), (307, 82), (343, 162), (149, 214), (445, 179), (527, 210), (649, 163)]):
    lines = [(0, 1), (1, 2), (2, 3), (3, 0), (2, 4), (4, 5), (5, 6)]
    count = 0
    for k, (x, y) in enumerate(s):
        near = [s[a + b - k] for a, b in lines if k in (a, b) and max(a, b) < len(s)]
        count += sum((a - x) * (c - x) + (b - y) * (d - y) < 0 for (a, b), (c, d) in combinations(near, 2))
    return count


def check(s=[(153, 108), (307, 82), (343, 162), (149, 214), (445, 179), (527, 210), (649, 163)]):
    near = {0: (1, 3), 1: (0, 2), 2: (1, 3, 4), 3: (2, 0), 4: (2, 5), 5: (4, 6)}
    count = 0
    for k, ends in near.items():
        way = [degrees(atan2(s[e][1] - s[k][1], s[e][0] - s[k][0])) for e in ends if e < len(s)]
        for a, b in combinations(way, 2):
            turn = abs(a - b) % 360
            count += 90 < min(turn, 360 - turn) < 180
    return count

