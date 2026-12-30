"""ข้อ 3 — m + n = 12 and m − n = 6 give m = 9, n = 3 and mn = 27.

``check`` tries the powers; d is the 6."""
PARAMS = {'d': 6}
ANSWER = 27
VARIANTS = [{'d': 4}]


def solve(d=6):
    return (144 - d * d) // 4


def check(d=6):
    return next(m * n for m in range(13) for n in range(13) if 2 ** m * 2 ** n == 2 ** 12 and 2 ** m == 2 ** n * 2 ** d)

