"""ข้อ 23 — 2 · 2 · 2 · 2.

``check`` cuts the sheets again and again; n is the 4 of A4."""
PARAMS = {'n': 4}
ANSWER = 16
VARIANTS = [{'n': 5}]


def solve(n=4):
    return 2 ** n


def check(n=4):
    sheets = 1
    for _ in range(n):
        sheets += sheets
    return sheets

