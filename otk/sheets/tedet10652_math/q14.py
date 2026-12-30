"""ข้อ 14 — 116 books.

``check`` makes sets of ten; y is the number of yellow ones."""
PARAMS = {'y': 19}
ANSWER = 60
VARIANTS = [{'y': 17}]


def solve(y=19):
    return (32 + 25 + 40 + y) % 10 * 10


def check(y=19):
    books = 32 + 25 + 40 + y
    while books >= 10:
        books -= 10
    return sum(10 for _ in range(books))

