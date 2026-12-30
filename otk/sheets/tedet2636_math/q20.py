"""ข้อ 20 — Every third figure.

``check`` writes the figures down; n is the 20."""
PARAMS = {'n': 20}
ANSWER = 6
VARIANTS = [{'n': 31}]


def solve(n=20):
    return n // 3


def check(n=20):
    row = ''
    while len(row) < n:
        row += 'STC'
    return row[:n].count('C')

