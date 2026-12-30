"""ข้อ 16 — N/4 − N/6 = N/12 ≥ 10 gives N ≥ 120, so at least 20 large boxes.

``check`` tries the numbers of soaps; d is the 10."""
PARAMS = {'d': 10}
ANSWER = 20
VARIANTS = [{'d': 12}]


def solve(d=10):
    return 2 * d


def check(d=10):
    return next(n // 6 for n in range(1, 10000) if n % 4 == 0 and n % 6 == 0 and n // 4 - n // 6 >= d)

