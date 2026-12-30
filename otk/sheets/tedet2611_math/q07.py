"""ข้อ 7 — 10 ÷ 2; the other sides fit exactly.

``check`` puts the books in one by one; t is the 2 cm."""
PARAMS = {'t': 2}
ANSWER = 5
VARIANTS = [{'t': 3}]


def solve(t=2):
    return 10 // t


def check(t=2):
    used, books = 0, 0
    while used + t <= 10:
        used += t
        books += 1
    return books

