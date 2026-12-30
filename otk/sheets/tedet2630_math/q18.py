"""ข้อ 18 — Two triangles in every group of four.

``check`` writes the figures down; n is the 24."""
PARAMS = {'n': 24}
ANSWER = 12
VARIANTS = [{'n': 32}]


def solve(n=24):
    return 2 * n // 4


def check(n=24):
    row = ('TCPT' * n)[:n]
    return row.count('T')

