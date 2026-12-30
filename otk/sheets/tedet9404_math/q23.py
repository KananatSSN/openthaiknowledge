"""ข้อ 23 — Ten chords in five directions.

``check`` compares the chords as lines; n is the number of pins."""
from itertools import combinations
from math import cos, pi, sin

PARAMS = {'n': 10}
ANSWER = 5
VARIANTS = [{'n': 8}]


def solve(n=10):
    chords, at = [], 0
    while not chords or at:
        chords.append((at, (at + 3) % n))
        at = (at + 3) % n
    # chords are parallel when the sums of their pins agree
    return sum((a + b - c - d) % n == 0 for (a, b), (c, d) in combinations(chords, 2))


def check(n=10):
    pin = lambda k: (cos(2 * pi * k / n), sin(2 * pi * k / n))
    turns = [3 * k % n for k in range(n)]
    lines = {frozenset((k, (k + 3) % n)) for k in turns}
    way = []
    for line in lines:
        (a, b), (c, d) = (pin(k) for k in line)
        way.append((c - a, d - b))
    return sum(abs(a * d - b * c) < 1e-9 for (a, b), (c, d) in combinations(way, 2))

