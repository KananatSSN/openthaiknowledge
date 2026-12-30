"""ข้อ 3 — 27 squares of 4 cm².

``check`` uses Pick's theorem; p lists the nails at the corners."""
from math import gcd

PARAMS = {'p': [(5, 1), (6, 3), (8, 2), (7, 4), (8, 6), (6, 5), (6, 8), (9, 7), (7, 9), (3, 9), (1, 7), (4, 8), (4, 5), (2, 6), (3, 4), (2, 2), (4, 3)]}
ANSWER = 108
VARIANTS = [{'p': [(5, 1), (6, 3), (8, 2), (7, 4), (8, 6), (6, 5), (6, 8), (9, 7), (7, 9), (4, 9), (3, 9), (1, 7), (4, 8), (4, 6), (2, 6), (3, 4), (2, 2), (4, 3)]}]


def solve(p=[(5, 1), (6, 3), (8, 2), (7, 4), (8, 6), (6, 5), (6, 8), (9, 7), (7, 9), (3, 9), (1, 7), (4, 8), (4, 5), (2, 6), (3, 4), (2, 2), (4, 3)]):
    return abs(sum(a * d - b * c for (a, b), (c, d) in zip(p, [*p[1:], p[0]]))) * 2


def check(p=[(5, 1), (6, 3), (8, 2), (7, 4), (8, 6), (6, 5), (6, 8), (9, 7), (7, 9), (3, 9), (1, 7), (4, 8), (4, 5), (2, 6), (3, 4), (2, 2), (4, 3)]):
    sides = list(zip(p, [*p[1:], p[0]]))
    edge = sum(gcd(c - a, d - b) for (a, b), (c, d) in sides)
    inside = 0
    for x in range(11):
        for y in range(11):
            on = any((c - a) * (y - b) == (d - b) * (x - a) and min(a, c) <= x <= max(a, c) and min(b, d) <= y <= max(b, d) for (a, b), (c, d) in sides)
            hits = sum((b > y) != (d > y) and x < a + (c - a) * (y - b) / (d - b) for (a, b), (c, d) in sides)
            inside += not on and hits % 2
    return 4 * inside + 2 * edge - 4

