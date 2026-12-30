"""ข้อ 27 — With 35 mm along 168 mm: 4 · 2 · 3.

``check`` tries the three positions by filling; h is the height of the box."""
from itertools import permutations

PARAMS = {'h': 196}
ANSWER = 24
VARIANTS = [{'h': 170}]


def solve(h=196):
    return max(168 // a * (120 // b) * (h // c) for a, b, c in ((35, 60, 60), (60, 35, 60), (60, 60, 35)))


def check(h=196):
    count = lambda room, size: len(range(size, room + 1, size))
    return max(count(168, a) * count(120, b) * count(h, c) for a, b, c in set(permutations((35, 60, 60))))

