"""ข้อ 9 — Each side has one parallel diagonal.

``check`` compares the directions of all lines; n is the number of corners."""
from itertools import combinations
from math import cos, pi, sin

PARAMS = {'n': 5}
ANSWER = 5
VARIANTS = [{'n': 6}]


def solve(n=5):
    # the direction of the line from corner a to corner b depends on a + b
    kind = [(a + b) % n for a, b in combinations(range(n), 2)]
    return sum(kind.count(k) * (kind.count(k) - 1) // 2 for k in range(n))


def check(n=5):
    corner = [(cos(2 * pi * k / n), sin(2 * pi * k / n)) for k in range(n)]
    way = [(c - a, d - b) for (a, b), (c, d) in combinations(corner, 2)]
    return sum(abs(a * d - b * c) < 1e-9 for (a, b), (c, d) in combinations(way, 2))

