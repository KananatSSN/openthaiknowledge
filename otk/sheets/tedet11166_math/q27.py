"""ข้อ 27 — 15 straight ones, 16 around 2 by 2 frames and 9 around 3 by 3 frames.

``check`` tests all sets of 4 dots; w is the number of dots in a row."""
from itertools import combinations, product

PARAMS = {'w': 6}
ANSWER = 40
VARIANTS = [{'w': 5}]


def solve(w=6):
    return sum(k * (w - k) * (4 - k) for k in range(1, 4))


def check(w=6):
    count = 0
    dots = list(product(range(w), range(4)))
    for four in combinations(dots, 4):
        d = sorted((a - c) ** 2 + (b - e) ** 2 for (a, b), (c, e) in combinations(four, 2))
        count += d[0] == d[3] and d[4] == d[5] == 2 * d[0]
    return count

