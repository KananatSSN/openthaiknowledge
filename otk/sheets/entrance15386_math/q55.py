"""ข้อ 55 — 800 + 6a = 1.7(500 + 3a) gives a = 55.6, a whole 56.

``check`` tries whole numbers for the index nearest to 170."""
PARAMS = {'index': 170}
ANSWER = 56
VARIANTS = [{'index': 175}, {'index': 165}]


def solve(index=170):
    return round((100 * 800 - index * 500) / (3 * index - 600))


def check(index=170):
    return min(range(1, 2000), key=lambda a: abs(100 * (8 * 100 + 6 * a) / (5 * 100 + 3 * a) - index))
