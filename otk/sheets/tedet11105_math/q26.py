"""ข้อ 26 — Nine directions of lines give 15 distances.

``check`` uses all pairs of lines; n is the number of dots in a row."""
from fractions import Fraction
from itertools import combinations, product
from math import gcd

PARAMS = {'n': 4}
ANSWER = 15
VARIANTS = [{'n': 3}]


def solve(n=4):
    found = set()
    for u, v in product(range(n), range(-n + 1, n)):
        if gcd(u, v) != 1 or (u == 0 and v < 0):
            continue
        count = {}
        for x, y in product(range(n), repeat=2):
            count[u * y - v * x] = count.get(u * y - v * x, 0) + 1
        lines = [c for c, k in count.items() if k > 1]
        found |= {Fraction((a - b) ** 2, u * u + v * v) for a, b in combinations(lines, 2)}
    return len(found)


def check(n=4):
    dots = list(product(range(n), repeat=2))
    pairs = list(combinations(dots, 2))
    found = set()
    for (a, b), (c, d) in combinations(pairs, 2):
        u, v = b[0] - a[0], b[1] - a[1]
        if u * (d[1] - c[1]) == v * (d[0] - c[0]):
            t = u * (c[1] - a[1]) - v * (c[0] - a[0])
            if t:
                found.add(round(t * t / (u * u + v * v), 9))
    return len(found)

