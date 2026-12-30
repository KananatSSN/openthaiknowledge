"""ข้อ 8 — Beside f stand faces 4 cm high.

``check`` takes half the way round without the base and its opposite; col lists the heights in the column a, d, e, f and k the place of the base."""
PARAMS = {'col': (4, 7, 4, 7), 'k': 3}
ANSWER = 4
VARIANTS = [{'k': 2}]


def solve(col=(4, 7, 4, 7), k=3):
    return col[k - 1]


def check(col=(4, 7, 4, 7), k=3):
    return (sum(col) - 2 * col[k]) // 2

