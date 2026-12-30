"""ข้อ 28 — 10 · 106 − 9 · 104 = 124.

``check`` adds the books one by one; d is the 2 baht."""
PARAMS = {'d': 2}
ANSWER = 124
VARIANTS = [{'d': 3}]


def solve(d=2):
    return 10 * (90 + 8 * d) - 9 * (90 + 7 * d)


def check(d=2):
    books = [90, 90]
    while len(books) < 10:
        goal = 90 + d * (len(books) - 1)
        books.append(goal * (len(books) + 1) - sum(books))
    return books[-1]

