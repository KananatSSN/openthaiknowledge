"""ข้อ 4 — Two fifths of 425 pages are left: 170.

``num``/``den`` of the book is read. ``check`` marks pages in groups of ``den``."""

PARAMS = {'pages': 425, 'num': 3, 'den': 5}
ANSWER = 170
VARIANTS = [{'num': 2}, {'pages': 360, 'num': 5, 'den': 8}, {'pages': 210, 'num': 4, 'den': 7}]


def solve(pages=425, num=3, den=5):
    return pages * (den - num) / den


def check(pages=425, num=3, den=5):
    return sum(1 for p in range(pages) if p % den >= num)
