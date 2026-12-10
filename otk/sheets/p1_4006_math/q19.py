"""ข้อ 19 — 5 + 8 + 6 + 7 + 6 = 32 books, one book a picture (option 1).

The answer is the total of the pictures times per. ``check`` counts book by book."""

PARAMS = {'pics': [5, 8, 6, 7, 6], 'per': 1}
ANSWER = 32
VARIANTS = [{'per': 2}, {'pics': [5, 8, 6, 7, 9]}, {'pics': [1, 2, 3, 4, 5], 'per': 3}]


def solve(pics=[5, 8, 6, 7, 6], per=1):
    return sum(pics) * per


def check(pics=[5, 8, 6, 7, 6], per=1):
    t = 0
    for p in pics:
        for _ in range(p):
            t += per
    return t
