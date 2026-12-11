"""ข้อ 24 — the newcomers each year are 5, 15, 45, …, 5·3⁷, so after year 8 the total is 5(3⁸ − 1)/2 = 16,400.

The answer is the membership after the given year. ``check`` simulates year by year."""

PARAMS = {'start': 5, 'each': 3, 'year': 8}
ANSWER = 16400
VARIANTS = [{'year': 1}, {'each': 2, 'year': 10}, {'start': 7, 'each': 4, 'year': 5}]


def solve(start=5, each=3, year=8):
    return start * (each ** year - 1) // (each - 1)


def check(start=5, each=3, year=8):
    total, new = start, start
    for _ in range(year - 1):
        new *= each
        total += new
    return total
