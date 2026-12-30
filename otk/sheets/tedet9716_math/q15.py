"""ข้อ 15 — The book costs 6400 baht, so n > 32.

``check`` tries the group sizes; r is the 20 percent."""
PARAMS = {'r': 20}
ANSWER = 33
VARIANTS = [{'r': 25}]


def solve(r=20):
    return 40 * (100 - r) // 100 + 1


def check(r=20):
    book = 40 * 200 * (100 - r) / 100
    return next(n for n in range(1, 40) if 200 * n > book)

