"""ข้อ 10 — Two blocks: 2¹⁷ − 2¹² = 31 · 2¹² and 5¹² · 300000, whose product is 9.3 × 10¹⁸.

``check`` expands the whole 5 × 5 determinant; e is the last exponent."""
from itertools import permutations

PARAMS = {'e': 12}
ANSWER = 93 * 10 ** 17
VARIANTS = [{'e': 11}]


def solve(e=12):
    # rows divided by 5², 5⁴, 5⁶: [1, 5, 25], [1, 25, 625], [1, 25, 5^(e − 6)]
    return (2 ** 17 - 2 ** 12) * 5 ** 12 * (25 - 5) * (5 ** (e - 6) - 625)


def check(e=12):
    A = ((2, 2 ** 4, 0, 0, 0), (2 ** 8, 2 ** 16, 0, 0, 0), (0, 0, 5 ** 2, 5 ** 3, 5 ** 4), (0, 0, 5 ** 4, 5 ** 6, 5 ** 8),
         (0, 0, 5 ** 6, 5 ** 8, 5 ** e))
    total = 0
    for p in permutations(range(5)):
        term = (-1) ** sum(p[i] > p[j] for i in range(5) for j in range(i + 1, 5))
        for i in range(5):
            term *= A[i][p[i]]
        total += term
    return total
