"""ข้อ 45 — B², E³, R³, A, L: the x⁴ term of (1 + x + x²)(1 + x + x² + x³)²(1 + x)² is 34.

``check`` lists the different choices."""
from itertools import combinations

PARAMS = {'n': 4}
ANSWER = 34
VARIANTS = [{'n': 3}]


def solve(n=4):
    c = [1]
    for k in (2, 3, 3, 1, 1):
        c = [sum(c[i - j] for j in range(k + 1) if 0 <= i - j < len(c)) for i in range(len(c) + k)]
    return c[n]


def check(n=4):
    return len(set(combinations(sorted('BEERBARREL'), n)))
